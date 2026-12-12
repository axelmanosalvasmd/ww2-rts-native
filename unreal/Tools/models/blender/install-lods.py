"""Install the authored distance meshes after the catalog and its animated wheel copies."""
import argparse
from collections import Counter
import importlib.util
import json
from pathlib import Path
import struct
import uuid

import unreal

spec = importlib.util.spec_from_file_location('tc_model_import', Path(__file__).resolve().parents[1] / 'import-models.py')
catalog = importlib.util.module_from_spec(spec)
spec.loader.exec_module(catalog)
# A headless Python commandlet may have no live StaticMeshEditor subsystem.
# The LOD methods only act on their explicit mesh arguments in 5.8.
editor = (unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem)
          or unreal.get_default_object(unreal.StaticMeshEditorSubsystem))
lib = unreal.EditorAssetLibrary


def wheel_copy(source, path):
    """Mirror the wheel-only case in make-wheel-tracks.py. Each LOD has its own vertices."""
    doc, blob = catalog.read_glb(source.read_bytes())
    normalized, data = catalog.read_glb(path.read_bytes())
    prim = normalized['meshes'][0]['primitives'][0]
    a = doc['meshes'][0]['primitives'][0]['attributes']
    if '_TRACKDATA' in a or '_WHEELPIVOT' not in a:
        raise ValueError(f'expected a wheel-only LOD: {source}')
    pos = catalog.read_accessor(doc, blob, a['POSITION'])[0]
    if pos != catalog.read_accessor(normalized, data, prim['attributes']['POSITION'])[0]:
        raise ValueError(f'pivot order differs from vertex order: {source}')
    wheel = catalog.read_accessor(doc, blob, a['_WHEELPIVOT'])[0]
    count = len(wheel)//4
    for idx, pairs in enumerate((zip(wheel[0::4], wheel[1::4]), zip(wheel[2::4], wheel[3::4]),
                                 [(0, -1)]*count, [(0, 0)]*count), 4):
        acc = dict(bufferView=len(normalized['bufferViews']), componentType=5126, count=count, type='VEC2')
        prim['attributes'][f'TEXCOORD_{idx}'] = len(normalized['accessors'])
        normalized['accessors'].append(acc)
        normalized['bufferViews'].append(dict(buffer=0, byteOffset=len(data), byteLength=count*8, target=34962))
        data += b''.join(struct.pack('<ff', x, y) for x, y in pairs)
    normalized['buffers'][0]['byteLength'] = len(data)
    target = path.with_suffix('.wheels.glb')
    target.write_bytes(catalog.write_glb(normalized, data))
    return str(target)


def wheel_corners(source):
    """Count indexed corners, including static ones. Interchange can split vertices."""
    doc, blob = catalog.read_glb(source.read_bytes())
    prim = doc['meshes'][0]['primitives'][0]
    pivots = catalog.read_accessor(doc, blob, prim['attributes']['_WHEELPIVOT'])[0]
    indices = catalog.read_accessor(doc, blob, prim['indices'])[0]
    table = list(zip(*(iter(pivots),)*4))
    return Counter(table[i] for i in indices)


def check_motion(mesh, lod, source):
    if editor.get_num_uv_channels(mesh, lod) != 8:
        raise ValueError(f'{mesh.get_name()}: LOD {lod} lost motion UVs')
    desc = mesh.get_static_mesh_description(lod)
    actual = Counter()
    for i in range(desc.get_vertex_instance_count()):
        vi = unreal.VertexInstanceID(i)
        xy = desc.get_vertex_instance_uv(vi, 4)
        side = desc.get_vertex_instance_uv(vi, 5)
        row = desc.get_vertex_instance_uv(vi, 6)
        floor = desc.get_vertex_instance_uv(vi, 7)
        if (row.x, row.y, floor.x, floor.y) != (0., -1., 0., 0.):
            raise ValueError(f'{mesh.get_name()}: unexpected track on LOD {lod}')
        actual[(xy.x, xy.y, side.x, side.y)] += 1
    if actual != wheel_corners(source):
        raise ValueError(f'{mesh.get_name()}: LOD {lod} wheel pivot or radius mismatch')
    return sum(1 for pivot in actual if pivot[3] > 0)


def install(ue, dest, part, near_count, limit, verify, animated=()):
    mesh = lib.load_asset(dest)
    slots = len(part['slots'])
    if not mesh or len(mesh.get_editor_property('static_materials')) != slots:
        raise ValueError(f'expected {slots} existing material slots on {dest}')
    if not verify:
        # Import through the very same pipeline (vertex colors, authored normals, full precision UVs).
        temp = ue.import_part({'type': 'TCBlenderLODWork'}, dict(part, asset='SM_TCBlenderLOD_'+uuid.uuid4().hex))
        try:
            for i in range(slots):
                temp.set_material(i, mesh.get_material(i))
            if editor.set_lod_from_static_mesh(mesh, 1, temp, 0, True) != 1:
                raise RuntimeError('could not set LOD 1 on '+dest)
            if not editor.set_lod_screen_sizes(mesh, [1., limit]):
                raise RuntimeError('could not set distance on '+dest)
            # Animated copies come from a separate Interchange pass. Avoid
            # saving local paths for either the source mesh or its copy.
            mesh.set_editor_property('asset_import_data', unreal.AssetImportData(outer=mesh))
            if not lib.save_loaded_asset(mesh, only_if_is_dirty=False):
                raise RuntimeError('could not save LODs on '+dest)
        finally:
            lib.delete_loaded_asset(temp)
    if mesh.get_editor_property('asset_import_data').extract_filenames():
        raise ValueError('temporary import paths saved in '+dest)
    sizes = editor.get_lod_screen_sizes(mesh)
    triangles = [mesh.get_num_triangles(i) for i in range(len(sizes))]
    if len(sizes) != 2 or abs(sizes[1]-limit) > .0001 or triangles != [near_count, part['stats']['triangles']]:
        raise ValueError(f'{dest}: incorrect LODs {triangles}, sizes {list(sizes)}')
    if (len(mesh.get_editor_property('static_materials')) != slots or
            any(mesh.get_num_sections(lod) != slots for lod in (0, 1))):
        raise ValueError('extra LOD section on '+dest)
    for i in range(slots):
        if not mesh.get_material(i) or editor.get_lod_material_slot(mesh, 0, i) != editor.get_lod_material_slot(mesh, 1, i):
            raise ValueError(f'{dest}: inconsistent material for section {i}')
    result = dict(mesh=dest, triangles=triangles, screen=list(sizes), slots=slots,
                  sha256=catalog.sha256_file(ue.uasset_file(dest)))
    if animated:
        wheels = [check_motion(mesh, lod, src) for lod, src in enumerate(animated)]
        if not wheels[0] or wheels[0] != wheels[1]:
            raise ValueError(f'{dest}: wheel count changed between levels: {wheels}')
        result['wheels'] = wheels[0]
    return result


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--manifest', required=True, type=Path)
    ap.add_argument('--work', required=True, type=Path)
    ap.add_argument('--report', required=True, type=Path)
    ap.add_argument('--verify', action='store_true', help='Reopen in a fresh commandlet and check saved LODs')
    args = ap.parse_args()
    ue = catalog.UE(args)
    root = Path(catalog.content_models_dir())
    prov = json.loads((root/'ImportProvenance.json').read_bytes())
    by_key = {m['key']: m for m in prov['models']}
    motion = json.loads((root/'Motion/WheelTracks.json').read_bytes())['meshes']
    models = catalog.load_manifest(str(args.manifest))['models']
    native = {a['id']: a['files'][0] for a in json.loads(args.manifest.read_bytes())['assets']
              if a.get('files') and 'lod1' in a['files'][0]}
    records, seen = [], {}
    for m in models:
        if m['asset_id'] not in native:
            continue
        base = native[m['asset_id']]
        imported = by_key[m['key']]
        if base['sha256'] != imported['source_sha256']:
            raise ValueError('reimport changed LOD 0 for '+m['key'])
        far = base['lod1']
        file = args.manifest.parent/far['file']
        norm = catalog.normalize_model(dict(m, file=str(file)), str(args.work/catalog.safe(m['key'])))
        if norm['source_sha256'] != far['sha256']:
            raise ValueError('invalid LOD checksum for '+m['key'])
        parts = {p['name']: p for p in norm['parts']}
        if set(parts) != {p['part'] for p in imported['parts']}:
            raise ValueError('rigid parts changed on '+m['key'])
        for p in imported['parts']:
            dest, part = p['asset'], parts[p['part']]
            near_count = p['stats']['triangles']
            for end, sign in (('min', -1), ('max', 1)):
                if any(sign*(b-a) > .05 for a, b in zip(p['bounds_cm'][end], part['bounds'][end])):
                    raise ValueError(f'{dest}: LOD 1 expands the {end} bounds')
            if args.verify and (p.get('lod1_sha256') != far['sha256'] or
                                p['uasset_sha256'] != catalog.sha256_file(ue.uasset_file(dest))):
                raise ValueError('saved LOD or package changed on '+dest)
            if dest in seen:
                if seen[dest][0] != part['glb_sha256']:
                    raise ValueError('nonidentical distance meshes on a shared part: '+dest)
                if not args.verify:
                    p.update(uasset_sha256=seen[dest][1], lod1_sha256=far['sha256'])
                continue
            limit = {'prop': .092, 'piece': .089, 'foliage': .174}.get(m['category'], .125)
            result = install(ue, dest, part, near_count, limit, args.verify)
            seen[dest] = part['glb_sha256'], result['sha256']
            records.append(result)
            if not args.verify:
                p.update(uasset_sha256=result['sha256'], lod1_sha256=far['sha256'])
            copy = motion.get(dest+'.'+dest.split('/')[-1])
            if copy:
                if not args.verify:
                    part['glb'] = wheel_copy(file, Path(part['glb']))
                sources = (args.manifest.parent/base['file'], file)
                record = install(ue, copy['mesh'], part, near_count, limit, args.verify, sources)
                if args.verify and record['sha256'] != p.get('motion_uasset_sha256'):
                    raise ValueError('saved motion package changed on '+dest)
                p['motion_uasset_sha256'] = record['sha256']
                records.append(record)
            elif m['type'] in ('truck', 'lorry', 'train'):
                raise ValueError('regenerate WheelTracks before installing distance meshes')
    if not records:
        raise ValueError('no Blender LODs in manifest')
    if not args.verify:
        catalog.write_json(str(root/'ImportProvenance.json'), prov)
    catalog.write_json(str(args.report), dict(meshes=records, checked=len(records)))
    unreal.log(f'Blender LODs: {len(records)} meshes, matching section counts')


if __name__ == '__main__':
    main()
