"""Editable Blender previews of the catalog's projected and atlas materials."""
from pathlib import Path
from tempfile import TemporaryDirectory
import bpy
import numpy as np

_layers = {}
_root = None


def configure(root, layers):
    global _root
    _root = root
    _layers.clear()
    _layers.update({m['index']: m for m in layers if 'file' in m})


def image_node(mat, file, repeats=0):
    """Use the project's existing art, packed so the Blender library travels."""
    nodes, link = mat.node_tree.nodes, mat.node_tree.links.new
    name = str(Path(file).relative_to('client/textures'))
    img = bpy.data.images.get(name)
    if not img:
        img = bpy.data.images.load(str(_root/name))
        img.name = name
        img.pack()
    image = nodes.new('ShaderNodeTexImage')
    image.image = img
    image.location = (-1010, -120)
    if repeats:
        coord = nodes.new('ShaderNodeTexCoord')
        coord.location = (-1470, -120)
        scale = nodes.new('ShaderNodeVectorMath')
        scale.operation = 'SCALE'
        scale.location = (-1240, -120)
        scale.inputs['Scale'].default_value = repeats
        link(coord.outputs['Object'], scale.inputs[0])
        image.projection = 'BOX'
        image.projection_blend = .21
        link(scale.outputs[0], image.inputs['Vector'])
    return image


def shader(name, roughness, metal=0):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    bsdf = nodes.get('Principled BSDF')
    bsdf.inputs['Roughness'].default_value = roughness
    bsdf.inputs['Metallic'].default_value = metal
    paint = nodes.new('ShaderNodeVertexColor')
    paint.layer_name = 'Paint'
    paint.location = (-845, 275)
    return mat, bsdf, paint.outputs['Color']


def relief(mat, bsdf, height, depth):
    bump = mat.node_tree.nodes.new('ShaderNodeBump')
    bump.location = (-355, -216)
    bump.inputs['Distance'].default_value = depth
    bump.inputs['Strength'].default_value = .52
    link = mat.node_tree.links.new
    link(height, bump.inputs['Height'])
    link(bump.outputs['Normal'], bsdf.inputs['Normal'])


def unit_material(index):
    layer = _layers.get(index)
    name = layer['name'] if layer else 'Enamel'
    cached = bpy.data.materials.get(name)
    if cached:
        return cached
    if layer is None:
        if index != -1:
            raise ValueError(f'Unknown material layer {index}')
        mat, bsdf, enamel = shader(name, .29, .13)
        mat.node_tree.links.new(enamel, bsdf.inputs['Base Color'])
        return mat
    mat, bsdf, tint = shader(name, layer['roughness'], layer['metalness'])
    nodes, link = mat.node_tree.nodes, mat.node_tree.links.new
    # The engine uses a 512-square texture array and normalises detail by
    # each layer's mean luminance. Use that same scale for the box projection.
    tex = image_node(mat, layer['file'], layer['texelsPerMetre']/512)
    pixels = np.empty(len(tex.image.pixels), dtype=np.float32)
    tex.image.pixels.foreach_get(pixels)
    mean = pixels.reshape(-1, 4).mean(axis=0)[:3]
    luminance = float(mean @ [.2126, .7152, .0722])
    height = nodes.new('ShaderNodeRGBToBW')
    height.location = (-711, -66)
    link(tex.outputs['Color'], height.inputs['Color'])
    factor = nodes.new('ShaderNodeMapRange')
    factor.location = (-525, 56)
    factor.inputs['From Min'].default_value = .55*luminance
    factor.inputs['From Max'].default_value = 1.65*luminance
    factor.inputs['To Min'].default_value = 1 - .45*layer['strength']
    factor.inputs['To Max'].default_value = 1 + .65*layer['strength']
    link(height.outputs[0], factor.inputs[0])
    mod = nodes.new('ShaderNodeVectorMath')
    mod.operation = 'SCALE'
    mod.location = (-283, 226)
    link(tint, mod.inputs[0])
    link(factor.outputs[0], mod.inputs['Scale'])
    link(mod.outputs[0], bsdf.inputs['Base Color'])
    relief(mat, bsdf, height.outputs[0], layer['relief'])
    return mat


def world_material(obj, source, kind, brick_png):
    """Preview the slot before applying the live instance tint and fog."""
    info = source['extras']['ww2']
    name = 'Landscape ' + (info['label'] or kind) + (' stems' if kind in ('grass', 'crop') else '')
    mat = bpy.data.materials.get(name)
    if not mat:
        mat, bsdf, tint = shader(name, .92)
        nodes, link = mat.node_tree.nodes, mat.node_tree.links.new
        mod = nodes.new('ShaderNodeVectorMath')
        mod.operation = 'MULTIPLY'
        mod.location = (-580, 254)
        mod.inputs[1].default_value = info['color']
        link(tint, mod.inputs[0])
        color = mod.outputs[0]
        if info['map']:
            file = info['map'].get('file')
            if not file and info['map'].get('procedural'):
                # The game generates its masonry swatch in the importer.
                file = 'client/textures/tc-brick.png'
                if not bpy.data.images.get('tc-brick.png'):
                    with TemporaryDirectory() as path:
                        tmp = Path(path)/'tc-brick.png'
                        tmp.write_bytes(brick_png())
                        bpy.data.images.load(str(tmp)).pack()
            scale = next((1/s['metresPerRepeat'] for s in info.get('shader', [])
                          if 'metresPerRepeat' in s), 0)
            image = image_node(mat, file, scale * (3.6 if kind == "haystack" else 1))
            pigment = image.outputs['Color']
            if file.endswith('foliage.webp'):
                link(image.outputs['Alpha'], bsdf.inputs['Alpha'])
                fill = nodes.new('ShaderNodeVectorMath')
                fill.operation = 'MULTIPLY_ADD'
                fill.location = (-681, -72)
                stalk = kind in ('grass', 'crop')
                fill.inputs[1].default_value = (1.2,)*3 if stalk else (.79, .80, .70)
                fill.inputs[2].default_value = (.201, .177, .062) if stalk else (.079, .133, .127)
                link(pigment, fill.inputs[0])
                pigment = fill.outputs[0]
            else:
                relief(mat, bsdf, pigment, .017)
            tex = nodes.new('ShaderNodeVectorMath')
            tex.operation = 'MULTIPLY'
            tex.location = (-281, 196)
            link(color, tex.inputs[0])
            link(pigment, tex.inputs[1])
            color = tex.outputs[0]
        link(color, bsdf.inputs['Base Color'])
    obj.data.materials.clear()
    obj.data.materials.append(mat)
