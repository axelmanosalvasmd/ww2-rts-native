"""Build the native art catalog after export-reference-models.mjs. See ../README.md."""
import argparse
import copy
import json
from pathlib import Path
import shutil
import sys
sys.dont_write_bytecode = True

import bpy

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from export import catalog, digest, encode
from transport import road_transport
from airfield import aerodrome
from airlift import airlift
from geometry import blender
from mathutils.bvhtree import BVHTree
from mathutils import Vector
from freight import FREIGHT, freight
from station import field_station, BUILDINGS
from yards import YARDS, freight_yard
from outposts import OUTPOSTS, outpost
from grove import PLANTS, plant
from countryside import COUNTRY, countryside
from surfaces import configure, world_material
from scenery import PROPS, PIECES, scenery
from village import VILLAGE, village

BUILDERS = {('unit', k): road_transport for k in ('truck', 'lorry')}
BUILDERS.update({("unit", k): freight for k in FREIGHT})
BUILDERS.update({("unit", k): field_station for k in BUILDINGS})
BUILDERS.update({("unit", k): freight_yard for k in YARDS})
BUILDERS.update({('unit', k): outpost for k in OUTPOSTS})
BUILDERS.update({('piece', k): countryside for k in COUNTRY})
BUILDERS.update({('piece', k): scenery for k in PIECES})
BUILDERS.update({('piece', k): village for k in VILLAGE})
BUILDERS.update({('prop', k): scenery for k in PROPS})
BUILDERS.update({('foliage', k): plant for k in PLANTS})
BUILDERS[('piece', 'leaves')] = plant
BUILDERS[('structure', 'airfield')] = aerodrome
BUILDERS[('plane', 'transport')] = airlift


def collection(parent, name):
    group = bpy.data.collections.new(name)
    parent.children.link(group)
    return group


def arrange(obj, group, position, entry, role, mounts, distant):
    """Display offsets never enter the export. Mesh origins stay at their game pivots."""
    group.objects.link(obj)
    bpy.context.scene.collection.objects.unlink(obj)
    obj['game_id'], obj['role'], obj['lod'] = entry['id'], role, int(distant)
    offset = (0, 0, 0)
    if mounts and role.endswith('_blades'):
        mount = mounts[int(role.split('_')[1])]
        offset = blender((mount['x'], mount['y'], mount['z']))
        obj['offset'] = offset
    obj.location = tuple(a+b for a, b in zip(position, offset))
    obj.hide_render = obj.hide_viewport = distant or role == 'prop_discs'


def top_colour(objects):
    """Fraction of visible surface carrying the player colour in an overhead view."""
    vertices, polygons, weights = [], [], []
    for role, obj in objects.items():
        if role == 'prop_discs':  # transparent spinner
            continue
        start = len(vertices)
        vertices.extend(v.co + Vector(obj.location) for v in obj.data.vertices)
        colour = obj.data.attributes['Owner'].data
        for face in obj.data.polygons:
            polygons.append(tuple(start+i for i in face.vertices))
            weights.append(colour[face.loop_start].value)
    tree = BVHTree.FromPolygons(vertices, polygons)
    x0, y0, _ = map(min, zip(*vertices))
    x1, y1, z = map(max, zip(*vertices))
    n = 96
    marked = visible = 0
    for i in range(n):
        for j in range(n):
            hit = tree.ray_cast((x0+(x1-x0)*(i+.5)/n, y0+(y1-y0)*(j+.5)/n, z+1), (0, 0, -1))[2]
            if hit is not None:
                marked += weights[hit] > .5
                visible += 1
    return round(100*marked/visible, 2)


def main(argv):
    parser = argparse.ArgumentParser()
    parser.add_argument('--base', type=Path, required=True, help='Original model export directory')
    parser.add_argument('--out', type=Path, required=True, help='Separate native export directory')
    parser.add_argument('--blend', type=Path, help='Save an editable Blender library')
    parser.add_argument('--only', nargs='+', help='Limit the native replacements to the named types')
    args = parser.parse_args(argv)
    if args.only:
        unknown = set(args.only) - {kind for _, kind in BUILDERS}
        if unknown:
            parser.error('unknown model types: ' + ', '.join(sorted(unknown)))
    base, out = args.base.resolve(), args.out.resolve()
    if args.blend and (args.blend.suffix.lower() != '.blend' or base in args.blend.resolve().parents):
        parser.error('--blend must name a .blend file outside the original export')
    if base == out or base in out.parents or out in base.parents:
        parser.error('base and out must be disjoint')
    manifest = json.loads((base/'manifest.json').read_bytes())
    if 'blender' in manifest:
        parser.error('--base must be an original export')
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.preferences.filepaths.save_version = 0
    out.mkdir(parents=True, exist_ok=True)
    for file in manifest['copied']:
        copy_file(base, out, file)
    configure(base/'textures', manifest['matLayers'])
    materials = {}
    for file in ('units/truck/truck-f0.glb', 'units/armory/armory-f0.glb'):
        doc, _ = catalog.read_glb((base/file).read_bytes())
        materials.update({m['name']: m for m in doc['materials']})
    made, groups = [], {}
    # Four factions share each row. Start in solid mode with the baked paint
    # visible, even on machines that have not compiled the preview shaders.
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type == 'VIEW_3D':
                view = area.spaces.active
                view.shading.color_type = 'VERTEX'
                view.region_3d.view_distance = 14
                view.region_3d.view_location = (0, 0, 1.5)
                view.overlay.show_floor = False
    y = 0.0
    last_kind = None
    for entry in manifest['assets']:
        category = entry['category']
        kind = entry.get('type') or entry.get('kind') or entry['id'].split('/')[-1]
        if category in ('plane', 'structure'):
            kind = entry['id'].split('/')[1]
        builder = BUILDERS.get((category, kind))
        if not builder or (args.only and kind not in args.only):
            for file in entry['files']:
                copy_file(base, out, file)
            continue
        file, = entry['files']
        raw = catalog_path(base, file['file']).read_bytes()
        if digest(raw) != file['sha256']:
            raise ValueError('checksum mismatch: ' + file['file'])
        source, _ = catalog.read_glb(raw)
        if builder in (countryside, village):
            # Opt into the existing painted surface path for corner shading.
            mat, = source['materials']
            surface = mat['extras']['ww2']
            surface['vertexColors'] = True
            surface['label'] = mat['name'] = surface['label'].removesuffix(')') + ', true)'
        look = file.get('look') or {}
        faction = entry.get('faction') or 0
        paint = 'VEHICLE_PAINT' if builder in (road_transport, freight) else 'PAINT'
        material = materials['unit-models.js '+paint] if category == 'unit' else None
        if builder == aerodrome:
            material, = source['materials']
        tag = Path(file['file']).stem
        old = file['drawnTriangles']
        if category not in groups:
            groups[category] = collection(bpy.context.scene.collection, category.title())
        if (category, kind) != last_kind:
            if made:
                y += 23 if category == 'plane' or last_kind[0] == 'plane' else 14
            last_kind = category, kind
            row = collection(groups[category], category + '/' + kind)
        group = collection(row, entry['id']) if entry.get('faction') is not None else row
        position = (faction*(23 if kind == 'train' else 16), y, 0)
        entry['source'] = dict(module='unreal/Tools/models/blender/'+builder.__module__+'.py',
                               call=builder.__name__, template=entry['source'], templateSHA256=file['sha256'])
        for distant in (False, True):
            mounts = entry['extras']['props'] if builder == airlift else []
            parts = builder(kind, faction, distant, mounts) if mounts else builder(kind, faction, distant)
            objects = {k: p.bake(f'{tag}.{k}.L{int(distant)}', look) for k, p in parts.items()}
            if material is None and builder != airlift:
                for name, obj in objects.items():
                    node = next(n for n in source['nodes'] if 'mesh' in n and (name == 'root' or n['name'] == name))
                    slot = source['meshes'][node['mesh']]['primitives'][0]['material']
                    world_material(obj, source['materials'][slot], kind, catalog.brick_png)
            data, stats, ids = encode(copy.deepcopy(source), objects, material, model_layers=builder == airlift)
            if distant:
                dest = 'lod1/'+file['file']
                file['lod1'] = dict(file=dest, **stats)
            else:
                dest = file['file']
                file.update(stats)
                entry['geometryIds'] = ids
                entry['tint'] = dict(owner='linear: _OWNERTINT', vehicle='linear: _VEHICLETINT',
                                     perSlotVariants=False, ownerColorMaterials=0) if look else None
            target = catalog_path(out, dest)
            target.parent.mkdir(exist_ok=True, parents=True)
            target.write_bytes(data)
            for role, obj in objects.items():
                arrange(obj, group, position, entry, role, mounts, distant)
            if category in ('unit', 'structure', 'plane'):
                layer = file['lod1'] if distant else file
                layer['ownerTopPercent'] = top_colour(objects)
                if layer['ownerTopPercent'] < 10:
                    raise ValueError(f"{tag}: player colour covers only {layer['ownerTopPercent']}% from above")
        print(f"{tag}  {old} -> {file['drawnTriangles']} / {stats['drawnTriangles']} triangles", flush=True)
        made.append(entry['id'])
    if not made:
        parser.error('no matching native models')
    manifest['blender'] = dict(version=bpy.app.version_string, models=made,
                               scripts={p.name: digest(p.read_bytes()) for p in sorted(HERE.glob('*.py'))
                                        if p.name not in ('install-lods.py', 'check.py')})
    catalog_path(out, 'manifest.json').write_text(json.dumps(manifest, indent=1, ensure_ascii=False)+'\n', encoding='utf-8')
    if args.blend:
        args.blend.parent.mkdir(parents=True, exist_ok=True)
        bpy.ops.wm.save_as_mainfile(filepath=str(args.blend.resolve()), compress=True)
    print(f'{len(made)} native models in {out}')


def catalog_path(root, path):
    dest = root/path
    if Path(path).is_absolute() or '..' in Path(path).parts or not dest.resolve().is_relative_to(root):
        raise ValueError('expected a relative catalog path: '+path)
    return dest


def copy_file(base, out, file):
    path = file['file']
    source = catalog_path(base, path)
    target = catalog_path(out, path)
    if target.is_file() and catalog.sha256_file(target) == file['sha256']:
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    if catalog.sha256_file(source) != file['sha256']:
        raise ValueError('checksum mismatch: '+path)
    shutil.copyfile(source, target)


if __name__ == '__main__':
    main(sys.argv[sys.argv.index('--')+1:])
