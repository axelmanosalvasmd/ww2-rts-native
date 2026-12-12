"""Write the game's glTF dialect from evaluated Blender corners, retaining its named pivots."""
import hashlib
import importlib.util
from pathlib import Path
import struct

from mathutils import Matrix, Vector
from geometry import gltf

spec = importlib.util.spec_from_file_location('tc_model_import', Path(__file__).resolve().parents[1] / 'import-models.py')
catalog = importlib.util.module_from_spec(spec)
spec.loader.exec_module(catalog)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def corners(mesh, painted):
    """Share corners only across identical shading, tint and deformation attributes."""
    mesh.calc_loop_triangles()
    attr = mesh.attributes
    colors, surfaces, owners, vehicles, wheels = (attr[k].data for k in ('Paint', 'Surface', 'Owner', 'Vehicle', 'Wheel'))
    uv = mesh.uv_layers.active.data
    vertices, indices = {}, []
    for tri in mesh.loop_triangles:
        if tri.area < 1e-10:
            raise ValueError(f'{mesh.name}: collapsed triangle in face {tri.polygon_index}')
        for i in tri.loops:
            j = mesh.loops[i].vertex_index
            key = (gltf(mesh.vertices[j].co), gltf(mesh.corner_normals[i].vector), tuple(colors[i].color[:3]),
                   (surfaces[i].value,), (owners[i].value,), (vehicles[i].value,), tuple(wheels[j].color),
                   tuple(uv[i].uv))
            indices.append(vertices.setdefault(key, len(vertices)))
    pos, normals, rgb, surface, owner, vehicle, wheel, tex = zip(*vertices)
    data = dict(POSITION=pos, NORMAL=normals, COLOR_0=rgb)
    channels = {}
    if any(u or v for u, v in tex):
        data['_UV'] = channels['uv'] = tex
    if painted:
        data['_MATID'] = surface
        channels['matId,-'] = [(m, 0) for m, in surface]
    if any(o or v for (o,), (v,) in zip(owner, vehicle)):
        data['_OWNERTINT'] = [(o,)*3 for o, in owner]
        data['_VEHICLETINT'] = [(v,)*3 for v, in vehicle]
        channels['ownerTint,vehicleTint'] = [(o, v) for (o,), (v,) in zip(owner, vehicle)]
    if any(w[3] > 0 for w in wheel):
        data['_WHEELPIVOT'] = wheel
        data['_WHEELSIDE'] = [(w[2],) for w in wheel]
        channels['wheelPivot.xy'] = [w[:2] for w in wheel]
        channels['wheelPivot.zw'] = [w[2:] for w in wheel]
        channels['wheelSide,-'] = [(w[2], 0) for w in wheel]
    data.update({f'TEXCOORD_{i}': v for i, v in enumerate(channels.values())})
    return data, indices, list(channels)


def encode(template, objects, material, *, model_layers=False):
    """Keep scene pivots, plus separate bark and masked leaves on the same rigid tree."""
    g = {k: template[k] for k in ('scene', 'scenes', 'nodes')}
    g.update(asset=dict(version='2.0', generator='Three Crossroads Blender'), meshes=[], materials=[material] if material else template["materials"],
             bufferViews=[], accessors=[])
    if material is None and 'extensionsUsed' in template:
        g['extensionsUsed'] = template['extensionsUsed']
    buf = bytearray()
    world = []
    geometry_ids = []
    total, faces, coords = 0, 0, 0

    def add(values, name):
        index = name == 'indices'
        count = len(values)
        dimension = 1 if index else len(values[0])
        flat = values if index else [x for v in values for x in v]
        binary = struct.pack(f'<{len(flat)}{"I" if index else "f"}', *flat)
        item = dict(bufferView=len(g['bufferViews']), componentType=5125 if index else 5126,
                    type=('SCALAR' if dimension == 1 else f'VEC{dimension}'), count=count)
        if name == 'POSITION':
            item.update(min=list(map(min, zip(*values))), max=list(map(max, zip(*values))))
        g['bufferViews'].append(dict(buffer=0, byteOffset=len(buf), byteLength=len(binary),
                                     target=34963 if index else 34962))
        g['accessors'].append(item)
        buf.extend(binary)
        return len(g['accessors'])-1

    parts = catalog.find_parts(template, {})
    parent = catalog._parents(template)
    exports = []
    for name, node, buckets, _ in parts:
        if name in objects:
            # An opaque unit part can combine its original painted sections.
            exports.append((name, node, buckets[0], 0))
            for extra in buckets[1:]:
                del g['nodes'][extra]['mesh']
        else:
            for bucket in buckets:
                target = g['nodes'][bucket]
                prim, = template['meshes'][target['mesh']]['primitives']
                exports.append((target['name'], node, bucket, prim['material']))
    if set(objects) != {piece[0] for piece in exports}:
        raise ValueError(f'wrong rigid parts: {list(objects)}, expected {exports}')
    for name, node, bucket, slot in exports:
        target = g['nodes'][bucket]
        if not catalog._is_identity(target):
            raise ValueError('expected identity bucket at ' + name)
        target['mesh'] = len(g['meshes'])
        start = len(buf)
        data, idx, channels = corners(objects[name].data, material is not None or model_layers)
        primitive = dict(attributes={k: add(v, k) for k, v in data.items()}, mode=4,
                         material=slot, indices=add(idx, 'indices'))
        g['meshes'].append(dict(name=target['name'], primitives=[primitive],
                                extras=dict(ww2=dict(attributes=list(data), texcoords=channels))))
        geometry_ids.append(digest(buf[start:]))
        total += len(data['POSITION'])
        faces += len(idx)//3
        coords = max(coords, len(channels))
        rest = Matrix(catalog._world(template, node, parent))
        world.extend(tuple(rest @ Vector(v)) for v in data['POSITION'])
    g['buffers'] = [dict(byteLength=len(buf))]
    result = catalog.write_glb(g, bytes(buf))
    dimensions = dict(min=list(map(min, zip(*world))), max=list(map(max, zip(*world))))
    stats = dict(bytes=len(result), sha256=digest(result), meshes=len(objects), bounds=dimensions,
                 uniqueVertices=total, drawnVertices=total, uniqueTriangles=faces, drawnTriangles=faces,
                 clampedColors=0, texcoords=coords, morphTargets=0)
    return result, stats, geometry_ids
