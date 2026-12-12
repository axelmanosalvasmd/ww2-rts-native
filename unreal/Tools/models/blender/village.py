"""The modular town kit. Local X spans the facade, Y runs along the ridge."""
from math import pi

from geometry import Finish, Part, SIDES, rect, ring

VILLAGE = ('gable', 'gableBrick', 'gableWood', 'gableStone', 'wall', 'brick', 'stone', 'wood', 'dark')
WASH = Finish(0xFFFAED, 13).value(1.45)
SHADE = Finish(0x857769, 13)
FRAME = Finish(0xBA9878, 5)
GLASS = Finish(0x536774, -1)


class Masonry(Part):
    def bake(self, name, look):
        # The map stretches each unit piece several metres in each axis.
        return super().bake(name, look, reach=.027)


def wall(p, kind):
    # Also used for piers, chimneys and small lengths of trim. A shallow
    # clipped edge catches the sun without opening seams between neighbours.
    pigment = WASH if kind != 'dark' else WASH.value(.87)
    if p.distant:
        p.box((0, 0, 0), (1, 1, 1), pigment)
        return
    cut = .014 if kind in ('wall', 'brick') else .008
    outline = rect(0, 0, 1, 1, cut)
    skirt = rect(0, 0, .994, .994, cut)
    p.stack([(-.5, skirt), (-.38, outline), (.416, outline), (.488, outline), (.5, skirt)], pigment,
            bands=[pigment.value(.58), pigment, pigment.value(.78), pigment.value(1.14)])


def gable(p, kind):
    """End grain, bargeboards and three types of attic light, in the existing gable part."""
    # The ends of a gable occupy the full width of the block underneath.
    p.loft([[(-.5, y, 0), (.5, y, 0), (0, y, .4)] for y in (.5, -.5)], WASH)
    trim = FRAME if kind == 'gableWood' else SHADE
    for yaw in (0, pi):
        with p.at(rot=(0, 0, yaw)):
            def patch(profile, depth, colour):
                p.patch([(x, -depth, z) for x, z in profile], colour)

            def slat(x, z, w, h, d, colour):
                patch(rect(x, z, w, h), d, colour)

            # A pale wash under the eaves carries onto the large roof end.
            for s in SIDES:
                edge = [(s*.481, .015), (0, .4), (0, .357), (s*.435, .011)]
                patch(edge[::s], .504, trim)
            slat(0, .017, .956, .032, .506, trim)
            if kind == 'gableWood':
                # Leave room for the existing barn opening on either end.
                for s in SIDES:
                    slat(s*.214, .101, .027, .186, .509, trim.value(.54))
                    if not p.distant:
                        p.beam((.398*s, -.504, .023), (.221*s, -.504, .166), .017, trim, .013)
                        for i in range(3):
                            x = s*(.064+.046*i)
                            h = .097-.013*i
                            slat(x, .216, .011, h, .505, SHADE.value(.43))
            elif kind == 'gableBrick':
                # Pair of louvred vents with block lintels.
                for s in SIDES:
                    x = s*.078
                    slat(x, .139, .112, .145, .508, GLASS)
                    if not p.distant:
                        for i in range(4):
                            slat(x, .09+.032*i, .109, .013, .51, FRAME)
                        p.box((x, -.505, .224), (.128, .018, .026), WASH)
                if not p.distant:
                    p.box((0, -.505, .061), (.302, .018, .021), WASH)
            elif kind == 'gableStone':
                n = 8 if p.distant else 16
                patch(ring(0, .167, .119, n), .507, trim)
                patch(ring(0, .167, .083, n), .509, GLASS.value(.69))
                if not p.distant:
                    a = ring(0, .167, .115, n)
                    b = ring(0, .167, .087, n)
                    for i in range(n):
                        patch((a[i-1], a[i], b[i], b[i-1]), .511, WASH.value(1 if i%2 else .71))
                    slat(0, .167, .012, .167, .512, WASH)
                    slat(0, .167, .167, .012, .513, WASH)
            else:
                # Plain plaster doubles as a field tent end, so keep this small.
                patch([(0, .089), (.076, .166), (0, .243), (-.076, .166)], .509, GLASS)
                if not p.distant:
                    for i in range(-1, 2):
                        slat(0, .166+.027*i, .133-.051*abs(i), .012, .512, FRAME)
                    for s in SIDES:
                        p.beam((s*.081, -.505, .166), (0, -.505, .247), .014, WASH, .016)


def village(kind, faction, distant):
    p = Masonry(distant=distant)
    if kind.startswith('gable'):
        gable(p, kind)
    else:
        wall(p, kind)
    return {'root': p}
