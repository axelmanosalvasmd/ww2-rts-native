"""Blender modelling tools for Three Crossroads. Metres, X forward, Y left, Z up."""
from contextlib import contextmanager
from dataclasses import dataclass, replace
from functools import lru_cache
from math import pi, sin, cos, tau

import bpy
from mathutils import Euler, Matrix, Vector
from mathutils.bvhtree import BVHTree
from surfaces import unit_material


@lru_cache(None)
def linear(hex_rgb):
    def decode(i):
        c = (hex_rgb >> i & 255) / 255
        return c / 12.92 if c < .04045 else ((c + .055) / 1.055) ** 2.4
    return tuple(decode(i) for i in (16, 8, 0))


@dataclass(frozen=True)
class Finish:
    rgb: int
    layer: int = 0
    owner: float = 0
    paint: float = 0
    gain: float = 1

    def value(self, factor):
        return replace(self, gain=self.gain * factor)


# Surface indices are the importer's model texture array. All finishes within a
# rigid part use one UE section, including the trim that takes the seat colour.
INK = Finish(0x202427, 4)
STEEL = Finish(0x53595A, 2)
EDGE = Finish(0x929590, 2)
RUBBER = Finish(0x303133, 4)
PLANK = Finish(0xA87949, 5)
OAK = Finish(0x765137, 5)
WOOD = Finish(0xCC9D68, 5)
CLOTH = Finish(0x9A8C67, 6)
ROPE = Finish(0xCEAF7C, 6)
BELT = Finish(0x503E31, 8)
GLASS = Finish(0x3F5F70, -1)
GLINT = Finish(0x85A9B2, -1)
STONE = Finish(0x99917F, 13)
CHALK = Finish(0xE9DDC0)
GOLD = Finish(0xE4AC50)
RED = Finish(0xB34C39)
SEAT = Finish(0x23211C, 0, owner=1)
SIDES = (-1, 1)
UP = Vector((0, 0, 1))


def paint(faction):
    # Preserve the per-instance paint contribution. A second pigment gives each
    # palette a different temperature even in the overhead light.
    return Finish((0x636035, 0x616262, 0x18594A, 0xB78651)[faction], paint=.57)


def canvas(faction):
    return Finish((0xA8996D, 0xA8A49A, 0x848E70, 0xD4AF78)[faction], 6)


def rect(x, y, width, depth, cut=0):
    a, b = width / 2, depth / 2
    if not cut:
        return [(x-a, y-b), (x+a, y-b), (x+a, y+b), (x-a, y+b)]
    c = min(cut, a*.98, b*.98)
    return [(x-a+c, y-b), (x+a-c, y-b), (x+a, y-b+c), (x+a, y+b-c),
            (x+a-c, y+b), (x-a+c, y+b), (x-a, y+b-c), (x-a, y-b+c)]


def ring(x, y, r, n, offset=0):
    return [(x + r*cos(offset + i*tau/n), y + r*sin(offset + i*tau/n)) for i in range(n)]


def gltf(v):
    return (v[0], v[2], -v[1])


def blender(v):
    return (v[0], -v[2], v[1])


class Part:
    """One editable mesh per moving piece. Sweep rings run CCW around their axis."""

    def __init__(self, faction=0, *, distant=False):
        self.faction = faction
        self.distant = distant
        self.vertices = []
        self.faces = []
        self.finishes = []
        self.uvs = []
        self.wheels = []
        self.wheel = (0, 0, 0, 0)
        self.frame = Matrix.Identity(4)

    @contextmanager
    def at(self, origin=(0, 0, 0), rot=(0, 0, 0), scale=(1, 1, 1)):
        prev = self.frame
        turn = Euler(rot) if isinstance(rot, tuple) else rot
        self.frame = prev @ Matrix.LocRotScale(Vector(origin), turn, Vector(scale))
        try:
            yield
        finally:
            self.frame = prev

    @contextmanager
    def axle(self, centre, radius):
        previous = self.wheel
        self.wheel = (*gltf(self.frame @ Vector(centre)), radius)
        try:
            yield
        finally:
            self.wheel = previous

    def points(self, coords):
        begin = len(self.vertices)
        self.vertices.extend(tuple(self.frame @ Vector(p)) for p in coords)
        self.wheels.extend([self.wheel] * (len(self.vertices) - begin))
        return list(range(begin, len(self.vertices)))

    def face(self, indices, finish, uv=None):
        self.faces.append(tuple(indices))
        self.finishes.append(finish)
        self.uvs.append(uv)

    def patch(self, points, finish, uv=None):
        self.face(self.points(points), finish, uv)

    def loft(self, rings, finish, *, caps=True, bands=None, top=None, bottom=None):
        sections = [self.points(row) for row in rings]
        n = len(sections[0])
        if caps:
            self.face(sections[0][::-1], bottom or finish)
        for k, (a, b) in enumerate(zip(sections, sections[1:])):
            assert len(a) == len(b) == n
            for i in range(n):
                j = (i + 1) % n
                self.face((a[i], a[j], b[j], b[i]), bands[k] if bands else finish)
        if caps:
            self.face(sections[-1], top or finish)

    def stack(self, sections, finish, **kwargs):
        self.loft([[(x, y, z) for x, y in profile] for z, profile in sections], finish, **kwargs)

    def box(self, centre, size, finish, bevel=0, rot=None):
        if rot is not None:
            with self.at(centre, rot):
                self.box((0, 0, 0), size, finish, bevel)
            return
        x, y, z = centre
        w, d, h = size
        low, high = z - h/2, z + h/2
        if bevel and not self.distant:
            # Three planes meet at a clipped corner, avoiding sliver faces
            # when this trim is only a few centimetres wide.
            b = min(bevel, min(size) * .44)
            outline = rect(x, y, w, d, b)
            base = self.points([(u, v, low + b) for u, v in outline])
            roof = self.points([(u, v, high - b) for u, v in outline])
            edge = finish.value(1.22)
            for i in range(8):
                j = (i + 1) % 8
                self.face((base[i], base[j], roof[j], roof[i]), edge if i % 2 else finish)
            for level, row, up in ((low, base, False), (high, roof, True)):
                inner = self.points([(u, v, level) for u, v in rect(x, y, w-2*b, d-2*b)])
                self.face(inner if up else inner[::-1], finish)
                for i in range(4):
                    a, j = 2*i, (i+1) % 4
                    strip = [row[a], row[a+1], inner[j], inner[i]]
                    tri = [row[a+1], row[2*j], inner[j]]
                    self.face(strip if up else strip[::-1], edge)
                    self.face(tri if up else tri[::-1], edge)
        else:
            outline = rect(x, y, w, d)
            self.stack([(low, outline), (high, outline)], finish)

    def beam(self, start, end, width, finish, depth=None):
        v = Vector(end) - Vector(start)
        self.box(Vector(start) + .5*v, (width, depth or width, v.length), finish,
                 rot=v.to_track_quat('Z', 'Y'))

    def cylinder(self, centre, radius, length, finish, n=10, axis='Z', top=None):
        with self.at(centre, {'X': (0, pi/2, 0), 'Y': (-pi/2, 0, 0), 'Z': (0, 0, 0)}[axis]):
            profile = ring(0, 0, radius, n)
            self.stack([(-length/2, profile), (length/2, profile)], finish, top=top)

    def tube(self, start, end, radius, finish, n=6):
        v = Vector(end) - Vector(start)
        with self.at(Vector(start) + v*.5, v.to_track_quat('Z', 'Y')):
            self.cylinder((0, 0, 0), radius, v.length, finish, n)

    def bake(self, name, look, *, dirt=.4, reach=.36):
        mesh = bpy.data.meshes.new(name)
        mesh.from_pydata(self.vertices, [], self.faces)
        if mesh.validate():
            raise ValueError(f'{name}: invalid Blender topology')
        mesh.update()
        mesh.calc_loop_triangles()
        obj = bpy.data.objects.new(name, mesh)
        bpy.context.collection.objects.link(obj)
        tree = BVHTree.FromPolygons(self.vertices, self.faces)
        # A small local contact bake. Use a deterministic hemisphere and a
        # short falloff, so a vehicle rotating in sunlight keeps its values.
        directions = [Vector((cos(i*2.4)*.8, sin(i*2.4)*.8, .6)) for i in range(7)] + [UP]
        ao = {}
        colors = mesh.color_attributes.new(name='Paint', type='FLOAT_COLOR', domain='CORNER')
        layers = mesh.attributes.new(name='Surface', type='FLOAT', domain='CORNER')
        owner = mesh.attributes.new(name='Owner', type='FLOAT', domain='CORNER')
        vehicle = mesh.attributes.new(name='Vehicle', type='FLOAT', domain='CORNER')
        wheel = mesh.attributes.new(name='Wheel', type='FLOAT_COLOR', domain='POINT')
        uv = mesh.uv_layers.new(name='Surface UV')
        # Adding CustomData layers can invalidate previously acquired RNA pointers.
        colors, layers, owner, vehicle, wheel = (mesh.attributes[k] for k in
                                                 ('Paint', 'Surface', 'Owner', 'Vehicle', 'Wheel'))
        for i, values in enumerate(self.wheels):
            wheel.data[i].color = values
        neutral, army = (linear(look.get(k, 0)) for k in ('owner', 'vehicle'))
        slots = {}
        for face in mesh.polygons:
            f = self.finishes[face.index]
            if f.layer not in slots:
                slots[f.layer] = len(mesh.materials)
                mesh.materials.append(unit_material(f.layer))
            face.material_index = slots[f.layer]
            normal = face.normal
            q = UP.rotation_difference(normal)
            rays = [q @ d for d in directions]
            for j, i in enumerate(face.loop_indices):
                vi = mesh.loops[i].vertex_index
                p = mesh.vertices[vi].co
                key = (vi, tuple(normal))
                if key not in ao:
                    shadow = 0
                    if reach > 0:
                        start = p + .003 * normal
                        for ray in rays:
                            distance = tree.ray_cast(start, ray, reach)[3]
                            if distance is not None:
                                shadow += 1 - distance/reach
                    ao[key] = 1 - .53 * shadow / len(rays)
                shade = ao[key] * (.98 + .02*normal.z) * (1 - .25*max(0, 1-p.z/.48))
                value = f.gain * max(.32, shade)
                o, v = f.owner * value, f.paint * value
                rgb = tuple(min(1, value*c + o*a + v*b) for c, a, b in zip(linear(f.rgb), neutral, army))
                colors.data[i].color = (*rgb, 1)
                owner.data[i].value = o
                vehicle.data[i].value = v
                stain = dirt * (.18 + .82*max(0, 1 - abs(p.z)/.9)) * (.9 + .1*sin(13*p.x + 15*p.y))
                layers.data[i].value = f.layer + stain*.5
                if self.uvs[face.index] is not None:
                    uv.data[i].uv = self.uvs[face.index][j]
        return obj
