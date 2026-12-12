"""Small repeated pieces with the map builder's original local frames and instance scales."""
from math import cos, sin, tau

from geometry import Finish, Part, SIDES, rect

COUNTRY = ('earth', 'shrub', 'chunk', 'bag', 'rail')
STONE = Finish(0xFFFAEF, 13)
LINEN = Finish(0xFFF9E9, 6)
TIMBER = Finish(0xFFF5D3, 5)


def bank(p):
    # A unit mound becomes a hedge bank, a ridge or a pile of rubble. Each
    # cell rotates independently, so the widest course overlaps its neighbours.
    levels = [(-.085, .524), (.79, .344), (.989, .162)] if p.distant else [
        (-.087, .528), (.256, .489), (.607, .418), (.816, .336), (.978, .191)]
    n = 6 if p.distant else 11
    rows = []
    for j, (z, radius) in enumerate(levels):
        row = []
        for i in range(n):
            a = tau*i/n+.136*j
            r = radius*(1+.055*sin(4*i+.6*j))
            row.append((r*cos(a)+.048*z, r*sin(a), z+.046*cos(3*i+j)))
        rows.append(row)
    earth = Finish(0xFFEEE1, 13)
    p.loft(rows, earth, bands=[earth.value(.812+.102*j) for j in range(len(rows)-1)], top=STONE)
    if not p.distant:
        # Shale outcrops break the repeated earth profile on the exposed side.
        for x, y, z, angle in ((.327, .298, .295, .87), (.035, -.416, .406, -1.51), (-.246, -.244, .63, -2.35)):
            with p.at((x, y, z), (0, .48, angle)):
                p.stack([(-.112, rect(0, 0, .118, .211)), (.093, rect(0, -.018, .076, .162))],
                        STONE.value(.721), top=STONE)


def shrub(p):
    # The solid core sits *inside* the masked sprays. Lift the underside
    # off the skirt of earth and tuck the waist in between the branches.
    n = 5 if p.distant else 7
    levels = [(-.788, .482), (.067, .844), (.751, .519)] if p.distant else [
        (-.826, .422), (-.413, .728), (.14, .882), (.61, .714), (.839, .417)]
    rows = []
    for j, (z, w) in enumerate(levels):
        row = []
        for i in range(n):
            a = tau*i/n+.311*j
            r = w*(1+.106*sin(7.8*i-2*j))
            row.append((r*cos(a), .858*r*sin(a), z+.087*sin(i*7+j*3)))
        rows.append(row)
    moss = Finish(0xD7FFD5, 6)
    p.loft(rows, moss, bands=[moss.value(.789+.086*i) for i in range(len(rows)-1)], top=moss)


def stone(p):
    # Broken brick, with the two rough end faces offset from one another.
    if p.distant:
        p.stack([(-.37, rect(-.023, 0, .831, .713)), (.332, rect(0, .04, .666, .565))], STONE)
        return
    outline = [(-.399, -.27), (.176, -.391), (.414, -.208), (.368, .302), (-.184, .399), (-.438, .134)]
    rows = []
    for j, (z, w) in enumerate(((-.391, .852), (.067, 1), (.36, .831))):
        rows.append([(x*w+.041*j-.056, y*w, z-.183*x+.034*cos(i*7+j)) for i, (x, y) in enumerate(outline)])
    p.loft(rows, STONE, bands=[STONE.value(.747), STONE.value(.93)])


def sack(p):
    # Squashed corners with a thin sewn lip. The long axis is X and the
    # origin is halfway through the layer, including when it is rotated.
    if p.distant:
        p.stack([(-.433, rect(0, 0, .891, .796)), (.099, rect(0, 0, 1, .96)),
                 (.454, rect(0, 0, .84, .78))], LINEN)
        return
    rows = []
    for j, (z, w, d) in enumerate(((-.474, .792, .717), (-.289, .933, .889), (-.013, .985, .977),
                                    (.041, .994, .989), (.297, .952, .876), (.468, .793, .692))):
        rows.append([(x+.016*sin(i*4+j), y+.025*sin(i*7+j), z+.053*cos(i*4+.57*j))
                     for i, (x, y) in enumerate(rect(0, 0, w, d, .145))])
    p.loft(rows, LINEN, bands=[LINEN.value(v) for v in (.749, .868, .616, .943, 1.04)])


def rail(p):
    # One repeating two-metre bridge bay. Inset the posts, keeping the
    # handrail flush with its neighbour and the deck clear.
    for side in SIDES:
        x = .807*side
        p.box((x, 0, .416), (.133, .136, .846), TIMBER.value(.814))
        if not p.distant:
            p.box((x, 0, .12), (.159, .153, .212), TIMBER.value(.502))
            p.box((x, 0, .765), (.151, .151, .057), TIMBER.value(.462))
            p.cylinder((x, 0, .667), .03, .159, TIMBER.value(.459), 5, 'Y')
    p.box((0, 0, .847), (1.999, .158, .114), TIMBER, bevel=.019)
    p.box((0, 0, .317), (1.999, .088, .097), TIMBER.value(.91))
    if not p.distant:
        for side in SIDES:
            p.beam((side*.74, 0, .396), (side*.146, 0, .768), .063, TIMBER.value(.757), .074)


def countryside(kind, faction, distant):
    p = Part(distant=distant)
    {'shrub': shrub, 'earth': bank, 'rail': rail, 'bag': sack, 'chunk': stone}[kind](p)
    return {'root': p}
