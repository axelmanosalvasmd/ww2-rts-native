"""A local aerodrome in the existing airfield frame. The runway runs east to west."""
from math import cos, pi, sin, tau

from geometry import (Part, Finish, INK, STEEL, EDGE, GOLD, CHALK, RED, GLASS, GLINT,
                      SEAT, SIDES, STONE, paint, rect)
from kit import crate, drum, emblem

TARMAC = Finish(0x514F4A, 12)
CEMENT = Finish(0xBCB295, 13)
WHITE = Finish(0xF2E6C6, 10)
ORANGE = Finish(0xE37B35, 6)


def field(p):
    p.box((0, -.926, .043), (6.19, 4.423, .086), CEMENT, .031)
    p.box((0, 2.179, .052), (8.60, 1.916, .105), TARMAC, .036)
    for s in SIDES:
        p.box((0, 2.179+.855*s, .112), (8.474, .043, .012), CHALK)
        for i in range(-2, 3):
            p.box((3.831*s, 2.179+.284*i, .115), (.56, .109, .014), WHITE)
        if not p.distant:
            for i in range(-4, 5):
                with p.at((i*.921, 2.179+.921*s, .114)):
                    p.box((0, 0, .029), (.121, .094, .058), STEEL)
                    p.cylinder((0, 0, .071), .035, .041, GOLD, 6)
    for i in range(-4, 5):
        p.box((i*.728, 2.179, .113), (.438, .085, .013), WHITE)
    p.box((-.976, .85, .092), (3.14, .72, .023), STONE)
    if not p.distant:
        for x in (-2.08, -.981, .135, 1.25, 2.372):
            p.box((x, -.941, .089), (.015, 4.268, .006), STONE.value(.68))
        for i in range(3):
            p.box((1.704, .376+.132*i, .094), (1.017, .07, .012), CHALK)


def hangar(p):
    body = paint(p.faction)
    # A shallow bowstring roof with a raised monitor. End trusses
    # frame the sliding doors and an open, shaded maintenance bay.
    with p.at((-1.113, -1.204, .091)):
        p.box((0, -.365, .578), (3.39, 2.68, 1.156), body.value(.728))
        p.box((0, 1.035, .589), (2.96, .156, 1.159), INK)
        for s in SIDES:
            p.box((s*1.627, 1.263, .575), (.14, .705, 1.15), body)
            p.box((s*1.082, 1.59, .556), (1.063, .088, 1.091), body.value(1.23), .018)
            p.box((s*.561, 1.65, .532), (.041, .044, 1.061), CHALK)
            if not p.distant:
                for j in range(5):
                    p.box((s*(.644+.2*j), 1.641, .788), (.162, .023, .198), GLASS)
                    p.box((s*(.644+.2*j), 1.645, .369), (.018, .022, .583), body.value(.64))
                p.box((s*1.079, 1.65, 1.02), (1.062, .048, .054), SEAT)
                for j in range(7):
                    p.box((s*1.701, j*.426-1.39, .813), (.036, .327, .264), GLASS)
                p.box((s*1.71, 0, .674), (.063, 3.23, .042), EDGE)
        p.box((0, 1.638, 1.101), (3.492, .153, .085), STEEL)
        # The roof carries one broad band flanked by light piping.
        n = 6 if p.distant else 12
        def skin(y, lift):
            return [(1.791*cos(i*pi/n), y, 1.14+lift+.555*sin(pi*i/n)) for i in range(n+1)]
        bands = [(-1.779, body), (.307, WHITE), (.365, SEAT), (1.05, WHITE), (1.108, body), (1.709, body)]
        for (y, finish), (z, _) in zip(bands, bands[1:]):
            p.loft([skin(z, 0), skin(y, 0)], finish, caps=False)
        for sign in SIDES:
            y = sign*1.709
            p.patch(skin(y, 0)[::(-sign)], body.value(.786))
            p.box((sign*1.775, -.035, 1.159), (.091, 3.49, .078), STEEL)
        if not p.distant:
            for y in (-1.748, -1.224, -.665, -.103, .307, 1.108, 1.665):
                p.loft([[a, b, c, d] for a,b,c,d in zip(skin(y-.028, -.012), skin(y+.028, -.012),
                          skin(y+.028, .037), skin(y-.028, .037))], body.value(.739))
        p.box((0, -.698, 1.688), (1.156, 1.473, .135), body.value(.716), .032)
        p.box((0, -.698, 1.769), (1.069, 1.38, .042), body.value(1.205))
        emblem(p, (0, -.694, 1.795), .461)
        for s in SIDES:
            p.box((s*.552, -.698, 1.672), (.044, 1.217, .134), GLASS)


def control(p):
    # The projecting gallery makes a recognisable crown in profile.
    with p.at((1.994, -1.816, .086)):
        body = paint(p.faction)
        p.stack([(0, rect(0, 0, 1.482, 1.42, .125)), (1.456, rect(0, 0, 1.237, 1.194, .101))], CEMENT)
        p.box((0, .682, .49), (.552, .103, .93), STEEL)
        p.box((0, .733, .624), (.386, .034, .303), GLASS)
        p.box((0, 0, 1.391), (1.799, 1.717, .139), body, .046)
        p.box((0, 0, 1.496), (1.521, 1.482, .094), SEAT)
        low = rect(0, 0, 1.321, 1.285, .235)
        high = rect(0, 0, 1.498, 1.462, .233)
        p.stack([(1.538, low), (2.032, high)], GLASS)
        if not p.distant:
            for (x, y), (u, v) in zip(low, high):
                p.beam((x, y, 1.501), (u, v, 2.054), .074, CHALK)
            for s in SIDES:
                p.beam((0, s*.645, 1.526), (0, s*.733, 2.046), .04, EDGE)
                p.beam((s*.662, 0, 1.526), (s*.751, 0, 2.046), .04, EDGE)
                p.box((s*.854, 0, 1.662), (.034, 1.612, .033), STEEL)
                p.box((0, s*.802, 1.662), (1.741, .034, .033), STEEL)
                for i in (-1,0,1):
                    p.box((s*.854, .8*i, 1.557), (.038, .038, .208), STEEL)
        p.box((0, 0, 2.07), (1.717, 1.65, .11), body.value(.727), .043)
        p.box((0, 0, 2.149), (1.606, 1.541, .067), SEAT)
        p.cylinder((0, 0, 2.275), .261, .217, STEEL, 8)
        p.cylinder((0, 0, 2.453), .169, .151, GOLD, 8)
        p.cylinder((0, 0, 2.563), .19, .069, STEEL, 8)


def windsock(p):
    with p.at((3.493, 3.357, 0), (0, 0, -.168)):
        p.cylinder((0, 0, .937), .044, 1.874, STEEL, 6)
        p.cylinder((0, 0, .173), .105, .346, INK, 7)
        p.tube((0, 0, 1.88), (.147, 0, 2.053), .021, CHALK)
        p.tube((0, 0, 1.88), (.147, 0, 1.709), .021, CHALK)
        n = 6 if p.distant else 10
        rows = []
        for i in range(6):
            r = .182-.019*i
            rows.append([(.142+.185*i, r*cos(tau*j/n), 1.887-.009*i*i+r*sin(tau*j/n)) for j in range(n)])
        p.loft(rows, ORANGE, bands=[ORANGE, WHITE, ORANGE, WHITE, ORANGE], bottom=INK)


def aerodrome(kind, faction, distant):
    p = Part(faction, distant=distant)
    field(p)
    hangar(p)
    control(p)
    windsock(p)
    if not distant:
        crate(p, (.998, -.701, .088), (.637, .567, .477), angle=.054)
        for i in range(3):
            drum(p, (1.757+.403*i, -.613, .099), .182, .476, paint(faction), CHALK)
    return {'body': p}
