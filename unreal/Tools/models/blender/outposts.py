"""Harbour, regional command, lookout and perimeter. Same metre footprints as the map."""
from math import cos, sin, pi, tau

from geometry import (Part, Finish, INK, STEEL, EDGE, PLANK, OAK, WOOD, ROPE, BELT, GLASS, GLINT,
                      STONE, CHALK, GOLD, RED, SEAT, SIDES, paint, canvas, rect, ring)
from kit import emblem, crate, drum, bedding, pennant
from station import window, door, foundation, roof_hip, mast, sandbags, PLASTER, LIME, TAR, SLATE, LAMP
from yards import deck, tyre, tied_load


def lifebuoy(p, centre, yaw, radius=.33):
    """Quartered cork ring hanging outside a rail, normal along local X."""
    with p.at(centre, (0, pi/2, yaw), (radius,)*3):
        n = 8 if p.distant else 16
        loops = []
        for width, z in ((.64, -.09), (.93, -.12), (1, .075), (.902, .19), (.628, .13)):
            loops.append(p.points([(x, y, z) for x, y in ring(0, 0, width, n)]))
        for i, row in enumerate(loops):
            prev = loops[i-1]
            for j in range(n):
                p.face((prev[j-1], prev[j], row[j], row[j-1]), CHALK if j % (n//4) == 0 else RED)


def harbour_crane(p):
    """Riveted lattice jib, suspended crate, small operator's box and counterweight."""
    coat = paint(p.faction)
    n = 8 if p.distant else 12
    yellow = Finish(0xD59942, 2)
    p.stack([(0, ring(0, 0, .764, n)), (.156, ring(0, 0, .744, n)),
             (.928, ring(0, 0, .449, n)), (1.104, ring(0, 0, .619, n))],
            STEEL, bands=[INK, coat, STEEL])
    p.box((-.239, 0, 1.188), (2.158, 1.716, .241), STEEL, .075)
    p.box((-.972, -.133, 1.654), (.743, 1.441, .958), coat, .083)
    p.box((-.992, -.128, 1.89), (.744, 1.471, .139), SEAT)
    p.box((.044, -.615, 2.074), (1.041, .772, 1.62), coat, .054)
    # The wraparound glazing is readable on a tiny silhouette.
    for side in SIDES:
        p.box((.044, -.615+side*.388, 2.353), (.889, .034, .764), GLASS)
        if not p.distant:
            p.box((.044, -.615+side*.416, 2.611), (.861, .021, .136), GLINT)
            p.box((-.123, -.615+side*.434, 2.371), (.056, .052, .82), coat)
    p.box((.571, -.621, 2.34), (.032, .667, .774), GLASS)
    p.box((.048, -.615, 2.888), (1.154, .921, .108), SEAT, .029)
    emblem(p, (.048, -.615, 2.953), .356)
    # The high sheave sits between two inclined struts.
    for s in SIDES:
        y = .269 + .267*s
        p.beam((-.808, y, 1.327), (-.425, y, 3.762), .122, yellow)
        p.beam((.556, y, 1.324), (-.425, y, 3.762), .092, STEEL)
        p.tube((-.436, y, 3.769), (3.377, .254+.147*s, 4.848), .034, INK, 5)
    p.cylinder((-.425, .269, 3.721), .162, .764, STEEL, n, 'Y')
    p.cylinder((.06, .273, 1.654), .308, .992, INK, n, 'Y')
    p.cylinder((.06, .273, 1.654), .158, 1.058, yellow, n, 'Y')

    def jib(t, side, upper):
        half = .269 - .122*t
        return (.11+3.311*t-upper*half*.68, .269+side*half, 1.693+3.171*t+upper*half*.74)

    for s in SIDES:
        for k in SIDES:
            p.beam(jib(0, s, k), jib(1, s, k), .106 if p.distant else .091, yellow)
        bays = 4 if p.distant else 8
        for i in range(bays):
            k = 1 if i%2 else -1
            t = i/bays
            p.beam(jib(t, s, k), jib((i+1)/bays, s, -k), .066, yellow.value(.8))
            if not p.distant:
                p.beam(jib(t, s, 1), jib(t, s, -1), .049, yellow)
                p.beam(jib(t, k, s), jib((i+1)/bays, -k, s), .05, yellow.value(.9))
    p.cylinder((3.419, .269, 4.858), .19, .524, INK, n, 'Y')
    p.cylinder((3.419, .269, 4.858), .119, .553, GOLD, n, 'Y')
    for s in SIDES:
        p.tube((3.446+s*.097, .269, 4.842), (3.454+s*.048, .269, 2.626), .026, INK, 5)
        p.tube((3.454, .269, 2.389), (3.454+s*.392, .269, 1.967), .034, ROPE, 5)
    p.box((3.454, .269, 2.511), (.221, .149, .334), RED, .034)
    crate(p, (3.454, .269, 1.236), (1.071, .861, .72), WOOD, OAK, label=True)


def shipyard(p):
    # Finger piers break the water-side edge. Mooring tyres and banded piles
    # tie the broad plank slab to the water even when seen behind the crane.
    deck(p, (-.874, 0, 0), 4.13, 3.601, .352, 17)
    for s in SIDES:
        deck(p, (2.018, s*1.262, 0), 1.69, 1.042, .352, 7)
        for x in (-2.754, -.749, .974, 2.648):
            p.cylinder((x, 1.782*s, .459), .174, .918, OAK, 7, top=WOOD)
            p.cylinder((x, 1.782*s, .753), .188, .175, STEEL, 7)
        if not p.distant:
            for x in (-1.91, .198, 1.844):
                tyre(p, (x, 1.879*s, .407), .354, (pi/2, 0, 0))
                p.tube((x+.152, 1.674*s, .374), (x, 1.938*s, .697), .029, ROPE)
    with p.at((-.415, .281, .352), (0, 0, -.603)):
        harbour_crane(p)
    # A low weather shed frames the crane and anchors the shore end of the
    # dock. Its striped, shallow barrel roof reads from either camera angle.
    with p.at((-2.212, -.102, .352)):
        p.box((0, 0, .741), (1.405, 3.058, 1.482), paint(p.faction), .037)
        for side in SIDES:
            p.box((0, side*1.486, .694), (1.46, .153, 1.436), OAK)
            window(p, (0, side*1.574, .878), .965, .574, side*pi/2, trim=WOOD)
        for i in range(5):
            y = (i-2)*.619
            p.box((.711, y, .798), (.087, .074, 1.574), STEEL)
        for i in (-1, 1):
            with p.at((i*.392, 0, 1.629), (0, i*.317, 0)):
                p.box((0, 0, 0), (.893, 3.307, .151), SLATE)
                p.box((0, -.391, .085), (.882, 1.761, .049), SEAT)
                for side in SIDES:
                    p.box((0, -.391+side*.93, .089), (.891, .086, .043), CHALK)
        p.box((0, 0, 1.804), (.112, 3.342, .091), STEEL)
    crate(p, (-.836, -1.211, .352), (.897, .787, .763), angle=.087, label=True)
    drum(p, (-.041, -1.253, .352), .267, .757, RED, CHALK)
    # Twin slip rails, tied by alternating sleepers in the gap between piers.
    for s in SIDES:
        p.box((1.947, .427*s, .216), (2.072, .108, .127), STEEL, rot=(0, .139, 0))
        p.box((2.012, 1.265*s, .366), (1.579, .556, .043), SEAT)
    for i in range(5):
        p.box((1.193+i*.384, 0, .227-i*.055), (.139, 1.521, .081), OAK)
    tied_load(p, (.237, 1.002, .351), 1.16, .885, .886)
    if not p.distant:
        for i in range(4):
            p.box((.174+i*.189, -1.113, .757), (.052, .103, .821), OAK)
        p.box((.458, -1.113, 1.143), (.863, .112, .08), WOOD)
        lifebuoy(p, (.439, -1.228, .851), -pi/2, .348)
    pennant(p, (-2.693, 1.346, 1.989), 1.743, 1.361, .806, -.083)


def tent(p, base, depth=4.04):
    """Field marquee with a sagging ridge, rolled flap and deep entrance."""
    roof = canvas(p.faction)
    with p.at(base):
        sections = []
        # Cross-section from the floor to the peak, looking down the tent.
        for i in range(3 if p.distant else 9):
            t = i/(2 if p.distant else 8)
            x = (t-.5)*depth
            sag = .119*sin(t*2*pi)**2
            profile = [(-1.046, 0), (1.046, 0), (.964, 1.392-sag), (.543, 1.637-sag),
                       (0, 2.161-sag), (-.543, 1.637-sag), (-.964, 1.392-sag)]
            sections.append([(x, y, z) for y, z in profile])
        p.loft(sections, roof, bands=[roof.value(.89 if i%3 == 0 else 1) for i in range(len(sections)-1)])
        p.box((depth/2+.013, 0, .791), (.042, 1.124, 1.565), TAR)
        bedding(p, (depth/2+.055, 0, 1.59), 1.327, .145, roof)
        for s in SIDES:
            p.beam((depth/2+.049, s*.596, 1.578), (depth/2+.052, s*.753, .073), .182, roof.value(.72))
            p.box((0, s*.977, 1.233), (depth, .066, .218), SEAT)
        if p.distant:
            return
        for section in sections[::4]:
            for a, b in zip(section[2:6], section[3:7]):
                p.beam(a, b, .063, BELT)
            for s in SIDES:
                x = section[0][0]
                p.tube((x, s*.937, 1.383), (x, s*1.291, .172), .02, ROPE, 5)
                p.box((x, s*1.291, .153), (.071, .104, .305), OAK)


def regional_base(p):
    """Command compound with two canvas wings and a raised central dispatch hall."""
    colour = paint(p.faction)
    foundation(p, 9.661, 9.924, .171, (-.145, 0, 0))
    with p.at((-.635, 0, .172)):
        p.stack([(0, rect(0, 0, 6.089, 4.009, .37)),
                 (.627, rect(0, 0, 5.836, 3.984, .362)),
                 (2.634, rect(0, 0, 5.836, 3.984, .362))], STONE, bands=[SLATE, PLASTER])
        p.box((0, 0, 2.603), (6.203, 4.355, .233), colour, .051)
        roof_hip(p, 2.784, .624, 6.457, 4.742, 5.191, 3.342, SLATE)
        p.box((-.524, 0, 3.83), (3.527, 2.942, .993), colour, .082)
        for s in SIDES:
            window(p, (2.922, s*1.129, 1.719), .689, .907, 0, colour)
            window(p, (-2.93, s*.855, 1.719), 1.145, .907, pi, colour)
            window(p, (-.524, s*1.466, 3.868), 3.013, .568, s*pi/2, STEEL)
            window(p, (-.526+s*1.758, 0, 3.868), 2.516, .568, 0 if s > 0 else pi, STEEL)
            p.box((3.782, s*.885, 1.341), (.157, .173, 2.433), colour)
            p.box((3.783, s*.885, .423), (.289, .292, .456), STONE, .038)
        door(p, (2.939, 0, .215), 1.019, 1.938, colour, STEEL)
        p.box((3.487, 0, 2.416), (1.425, 2.178, .134), SEAT, .046, (0, .168, 0))
        for i in range(3):
            p.box((3.403+.269*i, 0, .204-.089*i), (1.013, 1.632, .164), LIME, .019)
        p.box((-.524, 0, 4.362), (3.977, 3.313, .169), TAR, .033)
        p.box((-.524, 0, 4.47), (3.93, 3.269, .144), SEAT, .052)
        for s in SIDES:
            p.box((-.524+s*1.643, 0, 4.547), (.094, 3.181, .026), CHALK)
        emblem(p, (-.524, 0, 4.563), 1.12, (0, 0, pi/2))
        pennant(p, (-2.262, 1.301, 4.519), 1.913, 2.22, 1.015, -.184, pole=STEEL)
        if not p.distant:
            for i in range(6):
                p.box((1.812, (i-2.5)*.405, 3.478), (.698, .343, .154), colour, .032)
                p.box((1.812, (i-2.5)*.405, 3.563), (.491, .238, .045), STEEL)
    for s in SIDES:
        tent(p, (-.379, s*3.473, .178))
        # Limit the perimeter to four short returns, preserving the open courtyard.
        for pos, count, turn in [((3.884, 3.13*s, .17), 4, pi/2), ((2.974, s*4.546, .17), 3, 0)]:
            if p.distant:
                p.box((pos[0], pos[1], .461), (count*.643, .398, .584), ROPE.value(.74), rot=(0, 0, turn))
            else:
                sandbags(p, pos, count, 3, turn)
        for x in (-3.808, -3.025):
            drum(p, (x, s*3.547, .174), .346, 1.045, colour)
        crate(p, (2.373, 2.56*s, .172), (.989, .869, .884), angle=-.097*s)
        if not p.distant:
            crate(p, (2.311, 2.598*s, 1.076), (.754, .614, .613), WOOD, OAK, angle=.094*s, label=True)
            crate(p, (-3.755, s*2.628, .173), (1.093, .681, .647), angle=.043)
            p.box((3.622, s*1.104, .858), (.095, .11, 1.396), STEEL)
            p.box((3.622, s*1.104, 1.571), (.218, .217, .262), LAMP, .028)
            p.box((3.622, s*1.104, 1.741), (.34, .32, .091), SLATE, .021)
    mast(p, (-4.282, 1.95, .177), 6.354)


def lookout(p):
    """Tapered timber trestle with a roofed gallery, ladder and high signal pennant."""
    finish = paint(p.faction)
    for quarter in range(4):
        with p.at(rot=(0, 0, quarter*pi/2)):
            p.box((-1.482, -1.482, .16), (.519, .512, .32), STONE, .067)
            p.beam((-1.482, -1.482, .181), (-1.126, -1.126, 5.635), .228, OAK)
            for row in range(2):
                bottom = 1.468-.165*row
                high = bottom-.145
                a = .435+row*2.469
                b = a+2.264
                p.box((0, -bottom, a), (2*bottom+.265, .225, .188), PLANK)
                for s in SIDES:
                    p.beam((s*bottom, -bottom+s*.062, a), (-s*high, -high+s*.062, b), .137, PLANK)
                if not p.distant:
                    p.box((-bottom, -bottom, a+.121), (.279, .285, .187), STEEL)
            p.box((0, -1.833, 5.441), (3.69, .147, .36), OAK)
            p.box((0, -1.833, 6.349), (3.641, .121, .112), WOOD)
            for x in (-1.783, -.611, .611):
                p.box((x, -1.833, 5.974), (.116, .119, .851), PLANK)
            if not p.distant:
                p.box((0, -1.833, 5.947), (3.639, .072, .064), PLANK)
                p.box((0, -1.859, 5.449), (3.742, .137, .19), SEAT)
                p.beam((-1.589, -1.675, 5.344), (-1.218, -1.215, 4.03), .131, OAK)
            window(p, (0, -1.164, 6.986), 1.793, .758, -pi/2, finish, GLASS.value(.72))
            p.box((-1.143, -1.143, 6.573), (.153, .197, 2.081), OAK)
    deck(p, (0, 0, 5.319), 3.699, 3.704, .241, 17)
    p.box((0, 0, 6.534), (2.346, 2.347, 2.043), finish, .044)
    p.box((0, 0, 6.294), (2.382, 2.39, .218), SEAT)
    roof_hip(p, 7.716, .757, 3.834, 3.832, 1.728, 1.724, finish)
    p.box((0, 0, 8.47), (1.761, 1.758, .118), SEAT, .041)
    emblem(p, (0, 0, 8.54), .689, (0, 0, pi/2))
    if not p.distant:
        for s in SIDES:
            p.beam((.402*s, 1.166, .025), (.402*s, .472, 5.304), .09, OAK)
        for i in range(16):
            p.box((0, 1.111-i*.041, .252+i*.318), (.859, .121, .071), WOOD)
    pennant(p, (-1.19, 1.295, 7.852), 1.215, 1.411, .589, -.061, pole=STEEL)


def wall(p):
    """Interlocking cast panels with sloped footings and a coloured coping rail."""
    # The endpoints remain flat to meet the next two-metre repeat at either end.
    p.stack([(0, rect(0, 0, 2.04, 1.29)), (.291, rect(0, 0, 2.04, 1.29)),
             (.911, rect(0, 0, 2.04, .687)), (2.147, rect(0, 0, 2.04, .614))],
            STONE, bands=[SLATE, STONE.value(.84), STONE])
    p.box((0, 0, 2.193), (2.033, .731, .147), SEAT)
    p.box((0, 0, 2.329), (2.026, .784, .139), LIME, .034)
    p.box((0, 0, 1.566), (.34, .858, 1.646), STONE.value(.79), .022)
    p.box((0, 0, 2.39), (.437, .902, .172), SEAT, .028)
    for s in SIDES:
        p.box((s*.26, 0, 2.398), (.066, .757, .026), paint(p.faction))
    if p.distant:
        return
    for s in SIDES:
        p.box((0, s*.421, 1.981), (.292, .047, .277), STEEL)
        p.box((0, s*.446, 1.981), (.172, .019, .111), EDGE)
        for x in (-.631, .631):
            with p.at((x, s*.333, 1.469), (s*.031, 0, 0)):
                p.box((0, 0, 0), (.615, .018, .57), STONE.value(.877))
                p.box((0, 0, .29), (.619, .038, .036), STONE.value(.64))


def gateway(p):
    """Separate sliding leaf in the existing door frame, with a clear crown above."""
    coat = paint(p.faction)
    for s in SIDES:
        x = .892*s-.022
        p.stack([(0, rect(x, 0, .269, 1.292)), (.441, rect(x, 0, .269, 1.126)),
                 (1.022, rect(x, 0, .221, .655)), (2.56, rect(x, 0, .221, .655))],
                STONE, bands=[SLATE, STONE, STEEL])
        p.box((x, 0, 2.547), (.31, .725, .255), coat, .034)
        p.box((x, 0, 2.759), (.21, .268, .196), LAMP, .032)
        p.box((x, 0, 2.865), (.261, .291, .063), STEEL)
        if not p.distant:
            for y in SIDES:
                p.box((x, y*.322, 1.672), (.18, .057, 1.156), CHALK)
                for i in range(3):
                    p.box((x, y*.358, 1.221+.38*i), (.177, .044, .186), RED, rot=(0, -.268*s, 0))
    p.box((-.01, 0, 2.356), (2, .461, .184), TAR)
    p.box((-.01, 0, 2.503), (1.736, .618, .169), SEAT, .031)
    for s in SIDES:
        p.box((.512*s, 0, 2.592), (.11, .601, .02), CHALK)
    emblem(p, (0, 0, 2.618), .282, (0, 0, pi/2))


def gate_leaf(p):
    # Maintain the original asymmetry and origin of the nested door part.
    if p.distant:
        p.box((.15, 0, .931), (1.87, .093, 1.657), PLANK)
    else:
        for i in range(9):
            p.box((-.687+i*.209, 0, .931), (.205, .075, 1.655),
                  PLANK.value(.891+.149*sin(i*2.132)), .009)
    for x in (-.747, 1.047):
        p.box((x, 0, 1.148), (.104, .157, 2.095), STEEL)
    for z, finish in ((.185, STEEL), (1.671, SEAT), (2.127, STEEL)):
        p.box((.15, 0, z), (1.88, .136, .146), finish)
    for i in range(1, 8):
        p.box((-.749+i*.225, 0, 1.882), (.047, .054, .445), STEEL)
    for s in SIDES:
        p.beam((-.701, s*.059, .243), (.975, s*.059, 1.601), .071, paint(p.faction), .041)


OUTPOSTS = {'shipyard': shipyard, 'worldbase': regional_base, 'tower': lookout,
            'gate': gateway, 'wall': wall}


def outpost(kind, faction, distant):
    p = Part(faction, distant=distant)
    OUTPOSTS[kind](p)
    if kind == 'gate':
        leaf = Part(faction, distant=distant)
        gate_leaf(leaf)
        return {'body': p, 'door': leaf}
    return {'hull' if kind == 'worldbase' else 'body': p}
