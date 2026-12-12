"""Rail freight and open passenger boat. Both use a single instanced rigid hull."""
from math import cos, pi, sin, tau

from geometry import (Part, Finish, INK, STEEL, EDGE, PLANK, OAK, WOOD, ROPE, BELT,
                      GLASS, GLINT, CHALK, GOLD, RED, SEAT, SIDES, paint, canvas, rect, ring)
from kit import emblem, crate, drum, bedding
from outposts import lifebuoy
from yards import tied_load, tyre

BRASS = Finish(0xCE9147, 2)
SOOT = Finish(0x363D42, 2)
ENAMEL = Finish(0x384A4A, 0)
LAMP = Finish(0xFFF0BE, -1)


def rail_wheels(p, x, radius, big=False):
    n = 8 if p.distant else (16 if big else 12)
    if not p.distant:
        p.cylinder((x, 0, radius), .125, 1.535, INK, 6, 'Y')
    for s in SIDES:
        pivot = x, s*.771, radius
        with p.axle(pivot, radius), p.at(pivot, (-s*pi/2, 0, 0)):
            rim = ring(0, 0, radius, n)
            if p.distant:
                p.stack([(-.083, rim), (.102, rim)], INK, top=RED if big else STEEL)
                continue
            inner = ring(0, 0, radius*.828, n)
            p.stack([(-.082, rim), (.088, rim), (.089, inner)], INK, top=SOOT, bands=[INK, EDGE])
            p.cylinder((0, 0, .118), .32*radius, .151, RED if big else STEEL, 8, top=EDGE)
            if big:
                for spoke in range(5):
                    p.box((0, 0, .107), (radius*1.722, .077, .055), RED, rot=(0, 0, spoke*pi/5))
                p.cylinder((radius*.494, 0, .153), .079, .062, BRASS, 7)


def running_board(p, lo, hi, engine=False):
    mid = (lo+hi)*.5
    span = hi-lo
    p.box((mid, 0, .631), (span, 1.326, .392), SOOT, .057)
    p.box((mid, 0, .923), (span, 1.941, .211), STEEL if engine else OAK, .039)
    for s in SIDES:
        p.box((mid, s*.91, .914), (span+.013, .141, .108), RED if engine else STEEL)
        if p.distant:
            continue
        for end in (lo, hi):
            p.box((end, .504*s, .661), (.19, .228, .239), INK, .016)
        for end in (lo+.336, hi-.338):
            p.box((end, s*.829, .634), (.46, .318, .059), EDGE)


def carriage_roof(p, start, end, height, finish):
    """Arched tin roof with a rolled edge and bright metal seams."""
    n = 4 if p.distant else 10
    arc = [(-1.037+2.074*i/n, height+.187*sin(pi*i/n)) for i in range(n+1)]
    profile = [(y, z-.126) for y, z in arc]+arc[::-1]
    p.loft([[(x, y, z) for y, z in profile] for x in [start, end]], finish)
    if not p.distant:
        for x in (start+.072, end-.072):
            for (y, z), (v, w) in zip(arc, arc[1:]):
                p.beam((x, y, z), (x, v, w), .053, EDGE)


def engine(p):
    coat = paint(p.faction)
    running_board(p, 2.3, 9.696, True)
    for x in (4.561, 5.748, 6.935):
        rail_wheels(p, x, .566, True)
    for x in (2.996, 8.388, 9.171):
        rail_wheels(p, x, .345)
    n = 10 if p.distant else 18
    # Round boiler, dark smoke box, brass bands and a mushroom chimney.
    p.cylinder((6.314, 0, 1.58), .68, 4.28, coat, n, 'X')
    p.cylinder((8.714, 0, 1.58), .699, 1.191, SOOT, n, 'X')
    p.cylinder((9.319, 0, 1.58), .598, .191, STEEL, n, 'X', top=SOOT)
    p.cylinder((9.428, 0, 1.58), .335, .092, INK, n, 'X')
    emblem(p, (9.481, 0, 1.58), .277, (0, pi/2, 0))
    for x in ((8.139,) if p.distant else (4.743, 5.957, 7.103, 8.139)):
        p.cylinder((x, 0, 1.58), .709, .077, BRASS if x > 8 else STEEL, n, 'X')
    p.stack([(2.104, ring(8.692, 0, .364, n)), (2.317, ring(8.692, 0, .221, n)),
             (2.642, ring(8.692, 0, .249, n)), (2.763, ring(8.692, 0, .352, n)),
             (2.821, ring(8.692, 0, .348, n))], SOOT, bands=[STEEL, INK, SOOT, BRASS], top=INK)
    for x in ((5.406, 6.547), (5.334, 6.55, 7.427), (5.921,), (5.185, 6.918))[p.faction]:
        p.stack([(2.156, ring(x, 0, .339, n)), (2.471, ring(x, 0, .288, n)),
                 (2.567, ring(x, 0, .209, n))], coat, bands=[coat, BRASS])
    p.box((9.678, 0, .741), (.254, 1.835, .434), RED, .031)
    p.cylinder((9.457, 0, 2.205), .157, .285, BRASS, 8, 'X', top=LAMP)
    p.box((9.333, 0, 2.078), (.158, .114, .273), STEEL)
    p.box((3.475, 0, 1.804), (2.096, 1.82, 1.719), coat, .068)
    for s in SIDES:
        p.box((3.475, s*.91, 2.106), (1.614, .035, .659), GLASS)
        p.box((3.411, s*.941, 2.106), (.101, .067, .699), coat)
        p.box((3.476, s*.929, 1.537), (2.014, .019, .21), SEAT)
        p.box((4.531, s*.64, 2.146), (.028, .419, .604), GLASS)
        if not p.distant:
            p.box((3.472, s*.929, 2.317), (1.612, .019, .157), GLINT)
            p.box((3.697, s*.923, 1.778), (1.063, .06, .072), BRASS)
            p.tube((4.497, s*.764, 1.506), (8.792, s*.764, 1.506), .041, BRASS)
            for x in (4.74, 6.013, 7.127, 8.131, 8.767):
                p.tube((x, s*.638, 1.506), (x, s*.777, 1.506), .043, STEEL)
            p.cylinder((9.813, s*.593, .713), .165, .113, INK, 9, 'X')
            p.box((8.013, s*.709, .958), (.689, .512, .453), SOOT, .112)
    carriage_roof(p, 2.215, 4.696, 2.628, SEAT)
    # The placard straddles the highest roof seam.
    p.box((3.456, 0, 2.786), (1.298, 1.191, .106), SOOT, .038)
    emblem(p, (3.456, 0, 2.848), .512, (0, 0, pi/2))


def train(p):
    engine(p)
    for x in (2.104, -3.639):
        p.box((x, 0, .634), (.58, .349, .246), INK)
    for lo, hi in ((-9.6, -3.854), (-3.424, 1.907)):
        running_board(p, lo, hi)
        for x in (lo+.915, hi-.915):
            rail_wheels(p, x, .401)
    # Enclosed parcel van. Change direction at the diagonally braced door.
    colour = paint(p.faction)
    p.box((-.771, 0, 1.793), (5.22, 1.784, 1.591), OAK, .032)
    carriage_roof(p, -3.447, 1.936, 2.537, colour)
    for s in SIDES:
        y = s*.927
        p.box((-.771, y, 1.808), (1.731, .143, 1.516), PLANK, .062)
        for x in (-3.275, -1.647, .105, 1.733):
            p.box((x, y, 1.808), (.112, .124, 1.576), SOOT)
        p.box((-.775, y, 2.426), (5.137, .153, .143), SEAT)
        p.beam((-1.532, s*1.004, 1.128), (-.012, s*1.004, 2.344), .087, WOOD)
        if not p.distant:
            for j in range(6):
                p.box((-.771, .899*s, 1.138+j*.221), (5.179, .026, .212), PLANK.value(.82+.118*sin(j*4)))
            for x in (-2.539, .931):
                p.box((x, .931*s, 2.113), (.813, .092, .344), SOOT)
                for i in range(3):
                    p.box((x, .986*s, 1.997+.115*i), (.762, .086, .041), EDGE)
        # Open wagon with covered goods.
        p.box((-6.722, .843*s, 1.337), (5.662, .105, .633), PLANK)
        p.box((-6.719, .883*s, 1.649), (5.682, .117, .132), SEAT)
        for i in range(0, 5, 2 if p.distant else 1):
            p.box((-9.449+1.366*i, .921*s, 1.361), (.136, .114, .738), STEEL)
        p.box((-6.727+2.777*s, 0, 1.311), (.134, 1.667, .618), OAK)
    tied_load(p, (-5.368, 0, 1.022), 2.369, 1.536, 1.274)
    for y in SIDES:
        crate(p, (-7.361, .398*y, 1.03), (1.341, .749, .912), PLANK, OAK, label=y == 1)
        drum(p, (-8.983, y*.387, 1.031), .364, .989, colour)
    crate(p, (-7.41, -.123, 1.967), (1.223, .813, .636), WOOD, OAK, label=True)


def boat(p):
    """Timber well deck, painted gunwales, low helm and cork rings."""
    coat = paint(p.faction)
    outside = Finish(0x6D8286, 0, paint=.32)
    # Successive nested loops go up the flared hull, across the gunwale and
    # back down to the well. Top and bottom caps are the floor and keel.
    def outline(stern, bow, beam, cut):
        return [(stern, -.69*beam), (stern+cut, -beam), (3.987, -beam),
                (bow, -.969*beam), (bow, .969*beam), (3.987, beam),
                (stern+cut, beam), (stern, .69*beam)]

    p.stack([(-.29, outline(-4.687, 4.272, .995, .324)),
             (.112, outline(-4.918, 4.627, 1.282, .578)),
             (.231, outline(-4.954, 4.694, 1.307, .59)),
             (1.133, outline(-5.04, 5.183, 1.416, .627)),
             (1.232, outline(-5.057, 5.235, 1.472, .664)),
             (1.259, outline(-4.85, 5.078, 1.274, .697)),
             (.359, outline(-4.752, 4.539, 1.145, .673))], INK,
            bands=[SOOT, CHALK, outside, SOOT, coat, outside.value(.64)], top=OAK)
    p.box((-3.381, 0, .768), (2.976, 2.293, .926), coat, .113)
    p.box((-3.828, 0, 1.24), (1.91, 1.865, .082), SEAT, .029)
    emblem(p, (-3.848, 0, 1.29), .698, (0, 0, pi/2))
    # Bench seats and stowed canvas. Keep the gangway open to the square bow.
    for s in SIDES:
        p.box((1.281, s*.935, .739), (5.933, .435, .129), WOOD, .045)
        p.box((1.281, s*.937, .565), (5.932, .194, .362), OAK)
        p.box((.419, s*1.371, 1.265), (6.072, .174, .029), SEAT)
        p.box((-.263, s*1.369, .714), (8.294, .117, .123), STEEL)
        if not p.distant:
            for i in range(8):
                x = -3.981+1.107*i
                p.beam((x, s*1.152, .394), (x, s*1.263, 1.21), .072, STEEL)
                p.box((x, s*1.379, 1.253), (.078, .224, .082), EDGE)
            for x in (-4.102, 3.876):
                p.cylinder((x, 1.352*s, 1.333), .071, .188, SOOT, 7)
                p.box((x, 1.356*s, 1.426), (.389, .124, .061), STEEL, .023)
            for x in (-3.192, 2.948):
                tyre(p, (x, s*1.421, .674), .381, (pi/2, 0, 0))
                p.tube((x-.133, s*1.408, 1.277), (x, s*1.43, 1.025), .029, ROPE)
    if not p.distant:
        for i in range(7):
            p.box((1.283, (i-3)*.216, .376), (6.337, .205, .042), PLANK.value(.876+.127*sin(5*i)))
        bedding(p, (2.778, .976, .947), 1.529, .154, canvas(p.faction), 'X')
        crate(p, (-1.228, -.276, .395), (.952, .693, .711), angle=.088, label=True)
    # The raised, full-width ramp stands above the sides. A dark sill and
    # the two high cheeks frame the pale landing surface in the overhead view.
    with p.at((4.856, 0, 1.069), (0, .464, 0)):
        p.box((0, 0, 0), (.22, 2.653, 1.891), SOOT, .035)
        p.box((.123, 0, .046), (.056, 2.397, 1.621), outside.value(1.13), .022)
        p.box((-.128, 0, .029), (.086, 2.331, 1.571), EDGE)
        p.box((0, 0, .922), (.331, 2.785, .149), SEAT)
        for s in SIDES:
            p.box((0, s*1.303, .019), (.273, .145, 1.935), coat.value(.82), .017)
        for i in range(-2, 3):
            p.box((.166, .456*i, .048), (.083, .071, 1.578), STEEL)
            if not p.distant:
                p.box((-.19, 0, .281*i), (.061, 2.244, .071), STEEL)
    for s in SIDES:
        p.beam((3.372, s*1.375, 1.223), (5.244, s*1.331, 1.856), .124, coat, .191)
        if not p.distant:
            p.tube((3.891, s*1.337, 1.39), (5.081, s*1.364, 1.867), .034, ROPE, n=5)
    # Recessed helm leaves the front edge as the dominant shape.
    p.box((-2.147, .519, 1.311), (1.215, 1.104, .371), coat, .063)
    for s in SIDES:
        p.box((-2.166, .515+s*.549, 1.62), (1.217, .091, .402), coat)
    p.box((-1.571, .52, 1.693), (.114, 1.129, .576), SEAT, .018)
    if not p.distant:
        p.box((-1.566, .52, 2.051), (.066, .939, .171), GLASS)
        p.box((-1.56, .52, 2.157), (.129, 1.141, .066), EDGE)
        p.box((-2.461, .529, 1.671), (.169, .733, .565), OAK, .049)
    p.box((-2.42, -.579, 1.365), (.648, .842, .293), STEEL, .048)
    if not p.distant:
        for i in range(5):
            p.box((-2.417+(i-2)*.107, -.576, 1.519), (.063, .667, .033), EDGE)
        lifebuoy(p, (-1.487, .514, 1.354), 0, .306)
        lifebuoy(p, (-1.862, -.691, .832), 0, .369)


FREIGHT = {'train': train, 'lcvp': boat}


def freight(kind, faction, distant):
    p = Part(faction, distant=distant)
    FREIGHT[kind](p)
    return {'hull': p}
