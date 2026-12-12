// Models load by object path at runtime, so a successful cook can still leave
// holes in a faction. Compare the catalogues used for this build with its UFS list.
import { createHash } from 'node:crypto';
import { readdirSync, readFileSync } from 'node:fs';
import { basename, join } from 'node:path';

const [dir, manifest] = process.argv.slice(2);
const read = name => JSON.parse(readFileSync(join(dir, name), 'utf8'));
const { models } = read('ModelCatalog.json');
const { meshes } = read('Motion/WheelTracks.json');
const cooked = new Set(readFileSync(manifest, 'utf8').replace(/^\uFEFF/, '').split(/\r?\n/).map(line => line.split('\t', 1)[0]));
const parts = models.flatMap(model => model.parts);
const originals = new Set(parts.map(part => part.mesh));
const animated = Object.values(meshes);
if (!originals.size || !animated.length) throw new Error('Empty model or animation catalogue');
for (const source of Object.keys(meshes)) {
  if (!originals.has(source)) throw new Error('Animation has no catalogue mesh: ' + source);
}

// Linux can cook shaders that Metal rejects. In the source assets, Custom
// expressions store HLSL as ANSI or UTF-16. Two bare decimal branches make
// DXC emit doubles, including when a generator copies a node to a new material.
const content = join(dir, '..');
for (const file of readdirSync(content, { recursive: true })) {
  if (!/^MF?_.*\.uasset$/.test(basename(file))) continue;
  const text = readFileSync(join(content, file), 'latin1').replaceAll('\0', '');
  const pair = text.match(/\?\s*-?\d+\.\d+\s*:\s*-?\d+\.\d+\b/);
  if (pair) throw new Error('Use float suffixes for Metal in ' + file + ' at ' + pair[0]);
}

const required = new Set();
for (const part of [...parts, ...animated]) {
  for (const ref of [part.mesh, ...part.materials, ...(part.faded_materials ?? [])]) {
    if (!ref.startsWith('/Game/')) throw new Error('Expected a project asset: ' + ref);
    const name = ref.slice('/Game/'.length).split('.', 1)[0];
    required.add('ThreeCrossroads/Content/' + name + '.uasset');
  }
}
// Picking a nearby soldier uses the vertices and skin weights of the drawn
// pose. The imported static meshes alone can render it without these files.
const infantry = 'Infantry/Source/';
const { crowdBody, crowdCrown, meshes: kitMeshes, kits } = read(infantry + 'kits.json');
const poseMeshes = [crowdBody, crowdCrown, ...kitMeshes];
const partsByName = new Set(kitMeshes.map(mesh => mesh.name));
for (const kit of kits) {
  for (const { mesh } of kit.attachments) {
    if (!partsByName.has(mesh)) throw new Error('Unknown infantry attachment: ' + mesh);
  }
}
for (const { file, sha256 } of poseMeshes) {
  const bytes = readFileSync(join(dir, infantry, file));
  if (createHash('sha256').update(bytes).digest('hex') !== sha256) {
    throw new Error('Infantry selection geometry differs from kits.json: ' + file);
  }
  required.add('ThreeCrossroads/Content/Models/' + infantry + file);
}
const missing = [...required].filter(path => !cooked.has(path));
if (missing.length) throw new Error('Missing cooked model assets\n' + missing.join('\n'));
console.log('Verified', originals.size, 'catalogue meshes and', animated.length, 'animated copies with their materials and', poseMeshes.length, 'infantry selection meshes');
