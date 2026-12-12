"""Passenger and freight aircraft. All moving groups retain the catalog's local X axes."""
from math import cos, pi, sin, tau

from geometry import (Part, Finish, STEEL, EDGE, RUBBER, GOLD, CHALK, RED, GLASS, SEAT,
                      INK, SIDES, paint, rect)
from kit import emblem

ALLOY = Finish(0xB9BAAD, 9)
SILVER = Finish(0xCBD3CC, 9)
FACING = Finish(0x455457, 10)
WINDOW = Finish(0x193449, -1)


class Airframe(Part):
    def __init__(self, faction, *, distant=False):
        super().__init__(faction, distant=distant)
        self.smooth = set()

    def shell(self, sections, finish, **kwargs):
        start = len(self.faces)
        self.loft(sections, finish, **kwargs)
        self.smooth.update(range(start+1, len(self.faces)-1))

    def bake(self, name, look):
        obj = super().bake(name, look, dirt=0, reach=.166)
        for i in self.smooth:
            obj.data.polygons[i].use_smooth = True
        obj.data.update()
        return obj


def oval(x, z, width, height, n, square=False):
    def xy(t):
        return t if not square else (1 if t > 0 else -1)*abs(t)**.617
    return [(x, width*xy(cos(tau*i/n)), z+height*xy(sin(tau*i/n))) for i in range(n)]


def cabin(p, body, tri):
    # Window belts meet the windscreen at the last full frame. The freighter
    # has a squarer section and a stepped cockpit above the centre nacelle.
    n = 12 if p.distant else 24
    sections = [
        (-6.21, .701, .116, .114), (-5.68, .59, .281, .241), (-4.112, .419, .551, .559),
        (-3.28, .343, .677, .693), (-2.721, .287, .739, .762), (-2.536, .261, .766, .802),
        (-1.96, .181, .819, .894), (-1.788, .161, .832, .91), (-.706, .082, .934, .998),
        (1.099, .06, .934, .998), (3.472, .06, .934, .998), (4.177, .073, .914, .974),
        (4.785, -.127, .832, .693), (5.437, -.152, .678, .547), (5.806, -.149, .401, .357)
    ] if tri else [
        (-6.611, .452, .072, .077), (-6.161, .427, .236, .21), (-4.572, .366, .571, .502),
        (-3.606, .282, .72, .648), (-3.216, .256, .761, .694), (-3.03, .238, .786, .722),
        (-2.394, .186, .851, .806), (-2.239, .178, .866, .813), (-.647, .059, .998, 1.032),
        (1.553, .059, .998, 1.032), (3.706, .059, .998, 1.032), (4.569, .039, .982, 1.023),
        (5.327, -.098, .914, .793), (6.086, -.173, .684, .575),
        (6.501, -.173, .452, .429), (6.758, -.166, .211, .19), (6.834, -.162, .074, .065)
    ]
    panels = [body.value(.93)] + [body]*(len(sections)-2)
    panels[4:7] = [CHALK, SEAT, CHALK]
    panels[-1] = body.value(.723)
    # Fit the cockpit glazing into the skin itself. Across the front, two
    # swept panes follow the break at the nose with a slim metal mullion.
    rings = [oval(*sec, n, tri) for sec in sections]
    start = len(p.faces)+1
    p.shell(rings, body, bands=panels)
    quarter = n//4
    for side in SIDES:
        for panel, low, high in ((10, 1, 3), (11, 1, 6)):
            for i in range(max(1, round(low*quarter/6)), round(high*quarter/6)):
                # Index along the positive arc, then reflect across the spine.
                sector = i if side > 0 else n//2-i-1
                face = start+panel*n+sector
                p.smooth.discard(face)
                p.finishes[face] = GLASS if panel == 11 and i >= quarter//2 else WINDOW
            if not p.distant:
                def point(frame, i):
                    v = rings[frame][i]
                    return v[0], side*v[1], v[2]
                for i in range(low, high):
                    p.tube(point(panel+1, i), point(panel+1, i+1), .032, FACING, n=5)
                for i in ((low, 3, high) if panel == 11 and side > 0 else (low, 3)):
                    p.tube(point(panel, i), point(panel+1, i), .031, ALLOY, n=5)
                if panel == 10:
                    for i in (1, 2):
                        a, b = (tuple(.50*(u+v) for u, v in zip(point(10, j), point(11, j)))
                                for j in (i, i+1))
                        p.tube(a, b, .028, ALLOY, n=5)
    # Fine shoulders above the glazing. Keep the windows on both distance models.
    for s in SIDES:
        y = .931 if tri else .979
        for j in range(7):
            x = -.242+(.572 if tri else .594)*j
            if not p.distant:
                p.box((x, s*(y-.022), .221), (.388, .087, .433), ALLOY, .042)
            p.box((x, s*(y+.017), .22), (.321, .061, .319), WINDOW, .027)
            if not p.distant:
                p.box((x, s*(y+.05), .317), (.271, .014, .058), GLASS)
        p.box((1.459, s*(y+.019), -.045), (4.246, .036, .075), CHALK)
        if not p.distant:
            # The aft cargo hatch follows the taper of the fuselage.
            with p.at((-1.329, s*(y-.091), .176), (0, 0, .086*s)):
                p.box((0, 0, 0), (.967, .081, 1.122), body.value(.687), .027)
                p.box((0, s*.048, .022), (.84, .039, 1.019), body.value(1.05))
                p.box((.226, s*.073, .061), (.211, .031, .056), ALLOY)
    if not p.distant:
        p.cylinder((.191, 0, 1.171), .087, .267, body.value(.66), 7)
        p.tube((.181, 0, 1.26), (-.064, 0, 1.562), .036, EDGE)


def foil(x, y, z, width, thickness, simple):
    # A round leading edge and a thin trailing lip. X is forward.
    path = [(0, -.155), (.778, -.321), (1, .016), (.743, .567), (.284, .379)] if simple else [
        (0, -.153), (.224, -.204), (.642, -.329), (.901, -.346), (.977, -.189),
        (1, -.037), (.988, .147), (.935, .368), (.769, .621), (.603, .626),
        (.321, .391), (.14, .173), (0, -.015)]
    return [(x+w*width, y, z+h*thickness) for w,h in path]


def wings(p, body, tri):
    span = 9.682 if tri else 9.784
    for s in SIDES:
        def station(y):
            j = max(0, (y-2.69)/(span-2.69))
            x = -.902 + j*(.359 if tri else .61)
            chord = (4.167 if tri else 4.323) - j*(2.121 if tri else 2.553)
            if j > .9:
                r = (j-.9)*10
                x += (.49 if tri else .718)*r**2
                chord -= (1.124 if tri else 1.478)*r**2
            return x, s*y, (-.548 if tri else -.457)+j*.771, chord, .628-j*.387
        sections = [.577, 2.69, 3.818, 3.927, 4.698, 4.821, span-1, span-.586, span-.227, span]
        wing = [foil(*station(y), p.distant) for y in sections]
        shades = [body, body.value(.923), SILVER, SEAT, SILVER, body, body, body, body.value(.85)]
        p.shell(wing[::(-s)], body, bands=shades[::(-s)])
        x, _, z, chord, t = station(6.735)
        # The badge floats just above the upper camber. It is pitched to
        # match the wing and its local chord, so it reads in a bank.
        emblem(p, (x+.548*chord, s*6.735, z+.628*t+.032), .902,
               (-.052, -s*.082, pi/2))
        a,b = station(4.935),station(span-.623)
        if not p.distant:
            for w, height, col in ((.246, .318, FACING), (.916, .447, body.value(.676))):
                def point(st):
                    return (st[0]+w*st[3], st[1], st[2]+st[4]*height)
                p.beam(point(a), point(b), .035, col)
            p.box((b[0]+.36, s*(span-.46), b[2]+.039), (.39, .172, .151),
                  RED if s>0 else Finish(0x519E73, -1), .05)
        sections = [(-6.096, s*.048, .516, 2.147, .249), (-5.987, s*1.912, .524, 1.824, .183),
                    (-5.941, s*3.09, .557, 1.147, .146), (-5.792, s*3.344, .571, .565, .088)]
        if tri:
            sections = [(x+.212, y*.964, z+.064, w*.868, h) for x,y,z,w,h in sections]
        p.shell([foil(*a, p.distant) for a in sections[::(-s)]], body,
                bands=[body, SEAT, body][::(-s)])
    shape = ((.402, -5.126, 2.181, .245), (1.068, -5.268, 1.827, .169),
             (2.284, -5.676, 1.121, .12), (2.516, -5.719, .823, .099)) if tri else (
             (.243, -5.27, 2.706, .316), (.872, -5.389, 2.502, .232), (1.617, -5.69, 1.988, .184),
             (2.581, -5.928, 1.294, .117), (2.968, -5.979, .889, .078), (3.062, -5.989, .516, .053))
    p.stack([(z, rect(x, 0, w, d, d*.35)) for z, x, w, d in shape], body,
            bands=[body]*(len(shape)-2)+[SEAT])


def nacelle(p, origin, nose, body):
    n = 10 if p.distant else 18
    with p.at(origin):
        sections = [(-1.249 if nose else -3.765, .161, .214), (-1.64 if not nose else -.974, .554, .591),
                    (-.961 if not nose else -.826, .613, .639), (-.854 if not nose else -.754, .653, .658),
                    (-.351, .657, .66), (-.213, .602, .615), (-.174, .515, .523)]
        p.shell([oval(x, 0, w, h, n) for x,w,h in sections], body, top=INK,
                bands=[body.value(.866), body, EDGE, body, SEAT, ALLOY])
        p.cylinder((-.113, 0, 0), .226, .169, STEEL, n, 'X')
        if not p.distant:
            for i in range(9):
                a = tau*i/9
                with p.at(rot=(a, 0, 0)):
                    p.box((-.146, 0, .341), (.045, .103, .247), FACING)
        if p.faction == 1 and not nose:
            p.beam((-1.245, 0, -.067), (-.975, 0, -1.364), .119, STEEL)
            p.cylinder((-.996, 0, -1.364), .406, .221, RUBBER, n, 'Y')
            if not p.distant:
                p.cylinder((-.996, 0, -1.364), .195, .238, ALLOY, n, 'Y')


def propeller(distant, radius, count):
    p = Part(distant=distant)
    p.cylinder((0, 0, 0), .179, .159, ALLOY, 7 if distant else 12, 'X')
    for i in range(count):
        with p.at(rot=(tau*i/count, 0, 0)):
            stations = [(.113, .05), (.834, .102), (1, .024)] if distant else [
                (.084, .041), (.328, .093), (.664, .112), (.858, .086), (.969, .057), (1, .024)]
            p.stack([(v*radius, rect(.001, -.031*v, .054, 2*w)) for v,w in stations], INK,
                    bands=[INK]*(len(stations)-2)+[GOLD], top=GOLD)
    return p


def airlift(kind, faction, distant, mounts):
    tri = len(mounts) == 3
    body = paint(faction)
    p = Airframe(faction, distant=distant)
    cabin(p, body, tri)
    wings(p, body, tri)
    discs = Part(distant=distant)
    parts = {'airframe': p, 'prop_discs': discs}
    for i, mount in enumerate(mounts):
        point = (mount['x'], -mount['z'], mount['y'])
        nacelle(p, point, mount['z'] == 0, body)
        parts[f'prop_{i}_blades'] = propeller(distant, mount['r'], mount['n'])
        with discs.at(point):
            discs.patch(oval(0, 0, mount['r'], mount['r'], 12 if distant else 24), INK)
    return parts
