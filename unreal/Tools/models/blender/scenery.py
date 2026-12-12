"""Small scenery in metres and the village kit in TCStructures' unit frames."""
from math import cos, pi, sin, tau

from geometry import Finish, Part, SIDES, rect, ring

PROPS = ('rocks', 'fence', 'haystack', 'supplies')
PIECES = ('roof', 'window', 'pane', 'spire')
PALE = Finish(0xF8F1DE, 5)
WARM = Finish(0xEBC798, 5)
AGED = Finish(0xB5A995, 5)
IRON = Finish(0x575859, 2)
LIMESTONE = Finish(0xE4E1DC, 13)


def rocks(p):
    # A fractured face with tilted bedding planes. The rock on the far side
    # leans up against the first. A low skirt lets both sit on a slope.
    for j, (x, y, w, d, h, a) in enumerate((
        (-.134, .109, .532, .361, .394, .743), (.305, -.137, .365, .293, .269, .15),
        (-.235, -.311, .267, .181, .183, 1.48), (.389, .371, .178, .165, .105, -.087),
        (-.556, .033, .142, .119, .134, .027), (.067, -.517, .115, .088, .095, .63))):
        if j > 2 and p.distant:
            break
        with p.at((x, y, 0), (0, 0, a), (w, d, h)):
            rows = []
            n = (5 if p.distant else 8) if j < 2 else 5
            shape = [(-.18, .94), (.867, .72)] if p.distant else [(-.18, .94), (.38, 1), (.873, .67)]
            for level, radius in shape:
                row = []
                for i in range(n):
                    t = tau*i/n + j
                    r = radius*(.936 + .139*sin(38.1*t+j+level))
                    u, v = r*cos(t), r*sin(t)
                    row.append((u - .129*level, v + .17*level, level - .258*u + .063*v))
                rows.append(row)
            f = LIMESTONE.value(.96 + .114*sin(3.9*j))
            p.loft(rows, f, top=f.value(1.27), bands=[f.value(.69), f] if not p.distant else [f])


def fence(p):
    # One two-metre bay with a slight skew on the uprights and split rails.
    for s in SIDES:
        x = .918*s
        if p.distant:
            p.box((x, 0, .501), (.143, .124, 1.248), AGED)
            continue
        p.stack([(-.128, rect(x, 0, .144, .123)), (1.034, rect(x+.021, 0, .143, .126)),
                 (1.129, rect(x+.023, .009, .077, .094))], AGED, top=PALE, bands=[AGED, WARM])
    for j, h in enumerate((.385, .865)):
        with p.at((0, -.075, h), (0, -.02+.027*j, 0)):
            p.box((0, 0, 0), (2.013, .057, .143), WARM.value(.95+.143*j))
            if not p.distant:
                for s in SIDES:
                    p.cylinder((.927*s, -.031, .005), .024, .013, IRON, 5, 'Y')
    if not p.distant:
        p.beam((-.894, -.015, .262), (.919, -.015, .992), .091, AGED.value(1.13), .045)


def haystack(p):
    """Wind-combed layers over an irregular conical rick."""
    straw = Finish(0xFFF1BB, 6)
    n = 8 if p.distant else 13
    shape = [(-.12, .963), (.98, .897), (1.9, .243)] if p.distant else [
        (-.12, .915), (.547, .934), (1.098, .847), (1.62, .542), (1.86, .236)]
    rows = []
    for z, r in shape:
        row = []
        for i in range(n):
            a = i*tau/n
            s = r*(.948+.063*sin(i*4+z))
            row.append((s*cos(a)-.081*z, s*.949*sin(a), z+.073*cos(i*7+z)))
        rows.append(row)
    p.loft(rows, straw, bands=[straw.value(v) for v in
           ([.98, 1.1] if p.distant else [.693, .778, .876, 1.05])])
    p.cylinder((-.151, .013, 1.98), .064, .314, AGED.value(.49), n=5)
    if p.distant:
        return
    # Cascades of cut stalks with notched ends. One fold per bundle catches the light.
    for j, (count, z, root, tip, length) in enumerate((
            (21, .798, .803, 1.022, .724), (23, 1.35, .66, 1.009, .861),
            (20, 1.692, .371, .943, .785), (16, 1.949, .05, .702, .601))):
        for i in range(count):
            a = tau*i/count+.47*j
            u = cos(i*7.94+1.34*j)
            v = sin(i*3.99+j*9)
            w = (3.94+.37*v)*tip/count
            with p.at((-.082*z, 0, z+.042*u), (0, 0, a)):
                r, drop = tip+.047*u, length+.143*v
                h = .671*drop
                left, right, ridge, start, end = p.points([
                    (r, -w, -h), (r+.034*v, w, -h-.067*u),
                    (r+.076, .03*v, -drop), (root, -.633*w, -.026), (root+.02, .633*w, 0)])
                f = straw.value(.963+.181*u+.12*j)
                p.face((left, ridge, end, start), f)
                p.face((ridge, right, end), f.value(.842))
                for k in SIDES:
                    base = .45*root+.55*r
                    p.patch([(base, .43*w*k-.031, -.57*drop),
                             (r+.116, .621*w*k+.035*v, -drop+.054*u),
                             (base+.021, .43*w*k+.035, -.589*drop)], f.value(1.34))


def supplies(p):
    def parcel(pos, angle, size, finish):
        w, d, h = size
        with p.at(pos, (0, 0, angle)):
            p.box((0, 0, h/2), size, finish)
            if p.distant:
                return
            for s in SIDES:
                p.box((w*.334*s, 0, h/2), (.057, d+.026, h+.022), AGED.value(.647))
                p.box((0, d*.444*s, h+.009), (w, .055, .026), PALE)
            p.box((0, 0, h+.013), (.194, .128, .011), PALE)
    parcel((-.419, -.196, .004), -.11, (.797, .629, .494), WARM)
    parcel((-.401, -.201, .524), .074, (.665, .565, .47), AGED)
    parcel((.424, -.135, .008), .03, (.702, .614, .531), PALE.value(.862))
    with p.at((.204, .456, .004)):
        n = 6 if p.distant else 10
        p.cylinder((0, 0, .395), .277, .79, Finish(0xA7B2A2, 2), n, top=AGED)
        if not p.distant:
            for z in (.137, .642, .785):
                p.stack([(z-.023, ring(0, 0, .291, n)), (z+.02, ring(0, 0, .291, n))], IRON, caps=False)
            p.cylinder((-.17, -.045, .807), .045, .036, IRON, 6)


class Roof(Part):
    def bake(self, name, look):
        return super().bake(name, look, reach=.019)


def roof(p):
    # The runtime scales U by ridge length and V by slope length. Keep the
    # same UV phase across all steps, including the lip of each tile course.
    tile = Finish(0xFFFFFF, 13).value(1.26)
    shade = tile.value(.548)
    for side in (0, pi):
        with p.at(rot=(0, 0, side)):
            def span(v, height):
                return [(-.5+.5*v, y, .4*v+height) for y in (.5, -.5)]

            def strip(lo, hi, a, b, finish):
                p.patch(lo+hi[::-1], finish, [(-.5, a), (.5, a), (.5, b), (-.5, b)])

            strip(span(1, 0), span(0, 0), 1, 0, shade)
            strip(span(0, 0), span(0, .034), 0, .027, shade.value(1.24))
            n = 1 if p.distant else 7
            for i in range(n):
                a, b = i/n, (i+1)/n
                strip(span(a, .034), span(b, .026), a, b, tile.value(.947+.042*cos(i*7)))
                if i < n-1:
                    strip(span(b, .026), span(b, .034), b-.007, b, shade)
                for j in range(2):
                    ends = [span(a, 0)[j], span(b, 0)[j], span(b, .026)[j], span(a, .034)[j]]
                    p.patch(ends if j else ends[::-1], shade, [(0, a), (0, b), (.03, b), (.03, a)])
            if not p.distant:
                strip(span(0, .034), span(.008, .043), 0, .012, tile)
                strip(span(.008, .043), span(.017, .034), .012, .025, tile.value(.78))
            strip(span(.947, .029), span(.976, .051), .949, .974, tile.value(.947))
            strip(span(.976, .051), span(1, .049), .974, 1, tile)
            for y in SIDES:
                cap = [(x, .5*y, z) for x, z in [(-.0265, .4078), (-.012, .4414), (0, .449), (0, .422)]]
                p.patch(cap if y == 1 else cap[::-1], shade)


def window(p, shutters):
    # Outward is +Z in the catalogue (Blender -Y). The wall supplies the back.
    def panel(x, z, w, h, offset, material):
        p.patch([(x-w/2, -offset, z-h/2), (x+w/2, -offset, z-h/2),
                 (x+w/2, -offset, z+h/2), (x-w/2, -offset, z+h/2)], material)

    frame = Finish(0xF3EEDC, 5).value(1.21)
    panel(0, -.016, .877, 1.131, .028, frame)
    panel(0, -.021, .727, .947, .033, Finish(0x283C4C, -1))
    if not p.distant:
        panel(0, .295, .719, .312, .038, Finish(0x506678, -1))
        panel(0, -.01, .047, .954, .049, frame)
        for z in (-.195, .147):
            panel(0, z, .74, .042, .048, frame)
        for s in SIDES:
            p.box((s*.405, -.041, -.021), (.065, .089, 1.095), frame)
        p.box((0, -.047, .514), (.893, .093, .066), frame)
    p.box((0, -.059, -.549), (.9, .128, .095), frame)
    if shutters:
        for s in SIDES:
            panel(s*.608, -.022, .296, 1.092, .036, AGED)
            if not p.distant:
                for i in (-1, 0, 1):
                    panel(s*.608+i*.097, -.025, .088, 1.076, .051, PALE.value(.841+i*.102))
                for z in (-.398, .357):
                    panel(s*.607, z, .292, .071, .065, IRON)


def steeple(p):
    slate = Finish(0xE6F1FE, 13)
    p.stack([(0, rect(0, 0, 1, 1)), (.078, rect(0, 0, .984, .984)),
             (.171, rect(0, 0, .672, .672)), (.898, rect(0, 0, .054, .054))],
            slate, bands=[slate.value(.68), slate, slate.value(1.11)])
    p.cylinder((0, 0, .937), .021, .125, WARM, 6)
    if not p.distant:
        for z, r in ((.063, .505), (.17, .353), (.829, .064)):
            p.stack([(z, rect(0, 0, r*2, r*2)), (z+.025, rect(0, 0, r*1.89, r*1.89))],
                    PALE, caps=False)
        p.cylinder((0, 0, .928), .057, .053, WARM, 8)


def scenery(kind, faction, distant):
    p = (Roof if kind == 'roof' else Part)(distant=distant)
    if kind in ('pane', 'window'):
        window(p, kind == 'window')
    else:
        {'rocks': rocks, 'haystack': haystack, 'fence': fence, 'supplies': supplies,
         'roof': roof, 'spire': steeple}[kind](p)
    return {'root': p}
