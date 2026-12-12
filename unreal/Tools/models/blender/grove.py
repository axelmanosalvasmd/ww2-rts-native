"""Trees, hedgerows and field plants. Leaf cards trim solid, asymmetric crowns."""
from math import cos, sin, tau

from geometry import Finish, Part, ring

PLANTS = ('broadleaf', 'pine', 'poplar', 'bush', 'hedge', 'grass', 'crop')
LEAF = Finish(0xEBFFDE, 6)
COOL = Finish(0xE5F5D9, 6)
LIME = Finish(0xF6FFD6, 6)
BARK = Finish(0xFFE8C7, 5)


class Crown(Part):
    def bake(self, name, look):
        obj = super().bake(name, look, reach=0)
        mesh = obj.data
        # Open sky softens the light on the lower half. The normals describe
        # the whole tuft, so an overlapping pair of cards never looks folded.
        normals = []
        for face in mesh.polygons:
            face.use_smooth = True
            for vi in face.vertices:
                v = mesh.vertices[vi]
                d = .24 * face.normal + .76 * v.normal
                d.z = max(.59, .72 + .61*d.z)
                normals.append(tuple(d.normalized()))
        mesh.normals_split_custom_set(normals)
        mesh.update()
        return obj


class Trunk(Part):
    def bake(self, name, look):
        return super().bake(name, look, reach=.14)


def branch(p, knots, n, repeats=1):
    """Tapered limbs with an unbroken wrap of bark from the roots to the first forks."""
    rows = []
    for x, y, z, r in knots:
        rows.append(p.points([(a, b, z) for a, b in ring(x, y, r, n, .37)]))
    for j, (a, b) in enumerate(zip(rows, rows[1:])):
        for i in range(n):
            u, v = i*repeats/n, (i+1)*repeats/n
            h, t = knots[j][2]*.86, knots[j+1][2]*.86
            p.face((a[i-1], a[i], b[i], b[i-1]), BARK.value(.91+.12*sin(i*9)),
                   ((u, h), (v, h), (v, t), (u, t)))


def trunk(p, height, r, bend, roots=5):
    if p.distant:
        branch(p, [(0, 0, -.31, 1.16*r), (bend, .07, height, .42*r)], 5, 2)
        return
    branch(p, [(0, 0, -.31, 1.43*r), (0, 0, .47, r), (bend, -.08, .4*height, .83*r),
               (-bend*.28, .12, .67*height, .64*r), (bend, .05, height, .23*r)], 8, 2)
    for i in range(roots):
        a = tau*i/roots+.21
        with p.at(rot=(0, 0, a)):
            branch(p, [(2.16*r, 0, -.18, r*.43), (r, .01, .38, r*.44), (r*.54, 0, 1.13, r*.31)], 4)


# Interior faces sample a small, opaque swatch of the existing oak atlas.
# Full atlas cutouts belong at the edges, where holes reveal sky.
OAK_UV = ((.008, .507), (.493, .507), (.493, .989), (.008, .989))
HAZEL_UV = tuple((x+.5, y) for x, y in OAK_UV)
SPRUCE_UV = ((.008, .15), (.493, .15), (.493, .35), (.008, .35))
GRASS_UV = ((.517, .008), (.983, .008), (.983, .49), (.517, .49))


def cluster(p, centre, size, finish, seed, fringe=4, n=7):
    """A lopsided, tapered mass with branch sprays pitched over its shoulders."""
    w, d, h = size
    with p.at(centre, (0, 0, .37*seed), (w, d, h)):
        n = 5 if p.distant else n
        profile = [(-.51, .532), (.156, .88), (.709, .555)] if not p.distant else [(-.419, .754), (.57, .732)]
        rows = []
        for j, (z, rad) in enumerate(profile):
            row = []
            for i in range(n):
                a = tau*i/n+.26*j
                r = rad*(1+.148*sin(7.76*i+2.8*j+seed))
                row.append((r*cos(a)+.1*z, r*sin(a), z+.128*cos(8.8*i+seed)))
            rows.append(p.points(row))
        # Alternate atlas crops and orientation. The hazel has much finer leaves
        # than the oak, especially on long faces and the top of the crown.
        uv = [(.604, .621), (.89, .603), (.885, .884), (.611, .866)]
        oak = [(.139, .664), (.334, .638), (.356, .842), (.125, .823)]
        low, high = p.points([(-.08, -.12, -.811), (.11, -.04, 1)])
        for i in range(n):
            p.face([low, rows[0][i], rows[0][i-1]], finish.value(.73), uv[:3])
            for j, (a, b) in enumerate(zip(rows, rows[1:])):
                k = (i+seed) % 4
                sample = oak if k == 1 else uv
                p.face([a[i-1], a[i], b[i], b[i-1]], finish.value(.862+.115*j+.109*cos(4*i+seed)),
                       sample[k:]+sample[:k])
            p.face([high, rows[-1][i-1], rows[-1][i]], finish.value(1.13+.05*sin(i+seed)), uv[i%2:i%2+3])
        # Outward and downward sprays break up the dark edge of each lower
        # lobe. In the distance retain just three silhouettes around its waist.
        count = 3 if p.distant else fringe
        for i in range(count):
            angle = tau*(i+.49)/count + seed*.36
            width = .734 if p.distant else .521+.074*cos(i*3+seed)
            z = .021 if p.distant else -.156+.122*sin(i*7.14+seed)
            with p.at((.784*cos(angle), .784*sin(angle), z), (0, 1.151, angle)):
                p.patch([(-.59, -width, -.211), (.594, -width, .016),
                         (.596, width, -.054), (-.532, width, -.151)],
                        finish.value(.927+.095*cos(seed+i)), HAZEL_UV)
        if p.distant:
            return
        for i in range(fringe):
            a = tau*i/fringe + seed*.36
            with p.at((.749*cos(a), .749*sin(a), .426+.239*sin(7*i+seed)), (0, .67, a)):
                s = .56+.099*sin(17*i+seed)
                p.patch([(-s, -s, 0), (s, -s*.82, .06), (s, s, -.075), (-s, s, 0)],
                        finish.value(1.08), HAZEL_UV if (i+seed)%3 else OAK_UV)
        # A shallow spray masks the crown apex in the strategy view.
        with p.at((.069, -.042, .941), (-.073, -.17, seed)):
            p.patch([(-.56, -.54, -.13), (.62, -.63, 0), (.69, .486, -.121), (-.48, .61, -.055)],
                    finish.value(1.136), HAZEL_UV)


def oak(stem, p):
    trunk(stem, 8.82, .405, .218, 6)
    # Unequal major limbs keep the broad silhouette open on one side.
    for i, (x, y, z, r) in enumerate(((2.47, .29, 7.06, 2.12), (.92, 2.31, 8.21, 2.38),
                                      (-2.08, 1.71, 7.3, 2.18), (-2.05, -1.42, 8.04, 2.48),
                                      (.74, -2.55, 7.24, 2.37))):
        if not p.distant:
            branch(stem, [(.04, 0, 3.18+.34*i, .237), (x*.61, y*.53, z-2.09, .166), (x, y, z, .085)], 5)
        cluster(p, (x, y, z), (r, r*.961, r*1.12), LEAF.value(.799+.078*cos(i)), i, 7)
    cluster(p, (-.993, .741, 10.32), (2.652, 2.453, 2.93), LEAF, 6, 9)
    cluster(p, (1.471, -.65, 9.989), (2.557, 2.811, 2.52), LIME.value(.938), 7, 8)
    if not p.distant:
        for i, (x, y, z, r) in enumerate([(-1.37, -2.25, 10.1, 1.62), (2.48, 1.55, 9.77, 1.53),
                                          (.68, 1.743, 11.16, 1.47), (-3.197, -.18, 9.044, 1.294)]):
            cluster(p, (x, y, z), (r, r*.89, r), LIME.value(.91+.084*sin(i)), i+8, 6, 6)


def poplar(stem, p):
    trunk(stem, 13.37, .229, .091, 4)
    for j, (z, r) in enumerate([(5.9, 1.289), (9.22, 1.56), (12.15, 1.398), (14.56, .938)]):
        cluster(p, (.127*sin(4*j), -.095*j, z), (r, r*.953, 2.33 if j < 3 else 1.989),
                LIME.value(.651+.126*j), 3*j, 7)
        if not p.distant:
            for i in range(2):
                a = (i+j*.597)*3.142
                cluster(p, (r*.695*cos(a), r*.675*sin(a), z-.706), (r*.59, r*.473, 1.94),
                        LEAF.value(.706+.078*j), 1+i+3*j, 4, 5)


def pine(stem, p):
    trunk(stem, 12.42, .265, .066, 4)
    # Uneven whorls around the trunk. Overlap remains even as individual
    # needle cards disappear, keeping the conifer profile in the distance.
    for j in range(7):
        z = 2.57+j*1.524
        r = 3.536-j*.411
        n = 8 if p.distant else 16
        hue = COOL.value(.721+.042*j)
        with p.at((.086*sin(j), .05*cos(j), z), (0, 0, .713*j)):
            peak, base = p.points([(0, .05, 3.15 if j < 6 else 2.485), (0, 0, .48)])
            tips = []
            for i in range(n):
                a = i*tau/n
                ray = (1 if i%2 else .672) * r * (.93+.083*cos(6.1*j+4*i))
                x, y, h = ray*cos(a), ray*sin(a), .319*(i%2 == 0)+.174*sin(7*i+j)
                tips.append((x, y, h))
                if i%2 and not p.distant:
                    with p.at(rot=(0, 0, a)):
                        w = ray*.397
                        p.patch([(.087, -w*.62, 1.36), (ray*1.167, -w, h),
                                 (ray*1.14, w, h-.127), (.098, w*.716, 1.35)],
                                hue.value(1.073), SPRUCE_UV)
            around = p.points(tips)
            for i in range(n):
                uv = ((.624, .647), (.844, .658), (.735, .881))
                p.face([around[i-1], around[i], peak], hue.value(1.03+.156*sin(9*i+j)), uv)
                p.face([around[i], around[i-1], base], hue.value(.55), uv)


def thicket(p, hedge):
    if hedge:
        for i in range(3):
            cluster(p, ((i-1)*.819, .091*sin(i*4), .268+.154*sin(i*3.9)),
                    (.891, .872, 1.013), LEAF.value(.828+.058*i), i+2, 8, 6)
    else:
        cluster(p, (-.18, .107, .582), (.832, .711, .869), LIME, 7, 6, 6)
        cluster(p, (.398, -.167, .416), (.681, .619, .639), LEAF.value(.874), 9, 5, 5)


def meadow(p, crop):
    indices = (0, 1, 2, 5, 7, 9, 11, 12) if crop and p.distant else range(13 if crop else 4 if p.distant else 9)
    for i in indices:
        a = 2.39996*i
        if crop:
            w, h = .931, .802+.068*sin(i*4.88)
            x, y = ((i%3)-1)*.581, ((i//3)-1.5)*.421
        else:
            w, h = .754+.13*sin(7*i), .546+.144*cos(2*i)
            x, y = -.197+.57*cos(a), .549*sin(a)
        with p.at((x, y, -.032), (.17*sin(a), .15*cos(a), a)):
            p.patch([(-.46*w, 0, 0), (.46*w, 0, 0), (.556*w, -.102, h), (-.576*w, -.121, h)],
                    (LIME if crop else LEAF).value(.89+.108*sin(i*9)), GRASS_UV)


def plant(kind, faction, distant):
    leaves = Crown(distant=distant)
    if kind in ('broadleaf', 'pine', 'poplar'):
        bark = Trunk(distant=distant)
        # Leave gaps between neighbouring trees for roads and passing units.
        spread = {'broadleaf': .891, 'pine': .946, 'poplar': 1}[kind]
        with bark.at(scale=(spread, spread, 1)), leaves.at(scale=(spread, spread, 1)):
            {'broadleaf': oak, 'pine': pine, 'poplar': poplar}[kind](bark, leaves)
        return {'bark': bark, 'leaves': leaves}
    if kind in ('bush', 'hedge', 'leaves'):
        thicket(leaves, kind != 'bush')
    else:
        meadow(leaves, kind == 'crop')
    return {'root': leaves}
