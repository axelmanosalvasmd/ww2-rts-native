"""Freight stores and yards, modelled to be read primarily from the roof plan."""
from math import atan2, cos, hypot, pi, sin, tau

from geometry import (Part, Finish, INK, STEEL, EDGE, RUBBER, PLANK, OAK, WOOD,
                      ROPE, BELT, GLASS, GLINT, STONE, CHALK, GOLD, RED, SEAT,
                      SIDES, paint, canvas, rect, ring)
from kit import emblem, crate, drum, bedding, pennant, sack
from station import foundation, pitched_panel, window, door, sandbags, roof_hip, mast, TAR, JUTE, SLATE, LIME


def deck(p, at, width, depth, height, n):
    with p.at(at):
        p.box((0, 0, .42*height), (width, depth, height*.84), OAK)
        if p.distant:
            p.box((0, 0, .893*height), (width, depth, height*.214), PLANK)
            return
        step = width/n
        for i in range(n):
            p.box(((i-(n-1)*.5)*step, 0, height*.909), (step-.01, depth, height*.182),
                  PLANK.value(1.028+.14*sin(i*73)))
        for s in SIDES:
            p.box((0, s*depth*.497, .442*height), (width+.051, .073, .772*height), WOOD)
            for x in (-.394, 0, .394):
                p.box((x*width, s*depth*.506, .398*height), (.126, .087, height*.77), STEEL)


def tied_load(p, at, w, d, h):
    with p.at(at):
        tarp = canvas(p.faction)
        p.stack([(0, rect(0, 0, w, d, .061)), (.28*h, rect(0, 0, w*.96, d*.96, .076)),
                 (.325*h, rect(0, 0, w, d, .11)), (.917*h, rect(0, 0, w*.968, d*.95, .09)),
                 (h, rect(0, 0, w*.77, d*.818, .125))], tarp,
                bands=[PLANK, tarp.value(.69), tarp, tarp.value(1.185)])
        for s in SIDES:
            x = s*w*.252
            p.box((x, 0, h+.01), (.063, d*.836, .029), BELT)
            for t in SIDES:
                p.beam((x, t*d*.521, .03), (x, t*d*.487, h*.911), .059, BELT)
                p.beam((x, t*d*.487, h*.911), (x, t*d*.406, h+.01), .062, BELT)
                if not p.distant:
                    p.box((x, t*d*.51, h*.459), (.103, .062, .083), EDGE)
                    p.beam((s*w*.491, t*d*.346, h*.86), (s*w*.509, t*d*.261, h*.349),
                           .032, tarp.value(.771))


def depot(p):
    """Tall strapped tanks above a low open platform of bundled stores."""
    deck(p, (0, 0, 0), 3.759, 3.737, .25, 15)
    f = p.faction
    metal = paint(f)
    with p.at((0, 0, .25)):
        for i in range(2):
            h = (2.124, 1.746)[i]
            with p.at((-1.097, -.85+1.574*i, 0)):
                n = 10 if p.distant else 16
                p.stack([(0, ring(0, 0, .695, n)), (.128, ring(0, 0, .699, n)),
                         (.22, ring(0, 0, .633, n)), (h-.247, ring(0, 0, .633, n)),
                         (h-.147, ring(0, 0, .628, n)), (h, ring(0, 0, .469, n))],
                        metal, bands=[STEEL, metal, metal, SEAT, SEAT])
                for k in (1, 2):
                    p.cylinder((0, 0, h*k*.31), .654, .063, STEEL, n)
                p.cylinder((0, 0, h+.062), .347, .145, STEEL, n, top=SEAT)
                p.cylinder((0, 0, h+.155), .112, .049, GOLD, 8)
                if not p.distant:
                    p.tube((-.495, .516, .19), (-.495, .516, h-.318), .063, EDGE)
                    p.box((-.492, .518, .34), (.351, .384, .157), STEEL)
                    p.tube((-.495, .516, h-.318), (-.368, .376, h-.318), .064, EDGE)
        pennant(p, (-.169, -1.628, 0), 3.091, 1.703, .879, .107, STEEL)
        tied_load(p, (.739, .906, 0), 1.992, 1.595, 1.174)
        emblem(p, (.729, .905, 1.194), .449)
        crate(p, (.407, -.463, 0), (1.043, .913, .813), PLANK, WOOD)
        crate(p, (.431, -.477, .841), (.927, .824, .641), metal, OAK, .066, True)
        drum(p, (1.368, -.389, 0), .339, .976, metal, SEAT)
        drum(p, (1.384, -1.192, 0), .337, .975, RED)
        if not p.distant:
            for i in range(3):
                sack(p, (.492, -1.343, i*.243), .907, .492, .287, JUTE.value(.9+.095*i), -.08+.078*i)


def cache(p):
    """Open canopy with loose rolled sides, a centre seam and offset corner ropes."""
    f = p.faction
    deck(p, (0, 0, 0), 3.757, 3.756, .193, 14)
    with p.at((0, 0, .193)):
        for s in SIDES:
            for t in SIDES:
                p.box((1.251*s, 1.412*t, .984), (.115, .121, 1.987), OAK)
                p.tube((1.255*s, 1.409*t, 1.955), (1.764*s, 1.78*t, .062), .026, ROPE, 5)
                if not p.distant:
                    p.beam((1.245*s, 1.407*t, 1.386), (1.249*s, .879*t, 2.164), .062, WOOD)
                    p.box((1.259*s, 1.417*t, 1.804), (.145, .15, .172), ROPE)
            p.beam((1.255*s, 1.423, 1.967), (1.255*s, 0, 2.431), .093, OAK)
            p.beam((1.255*s, -1.423, 1.967), (1.255*s, 0, 2.431), .093, OAK)
            p.box((0, 1.402*s, 1.91), (2.752, .128, .116), OAK)
            bedding(p, (0, 1.448*s, 1.824), 2.784, .129, canvas(f), 'X')
        # Sewn panels, a slight sag between the poles, and contrasting binding.
        rows = []
        for x in (-1.574, -1.259, -.744, -.461, -.383, .383, .461, .744, 1.259, 1.574):
            def tarp(y):
                h = 2.473 - .315*abs(y) - .08*(1-(x/1.26)**2) - .058*abs(sin(y*1.85))
                return (x, y, h)
            rows.append([tarp(y) for y in (-1.566, -.829, 0, .829, 1.566)])
        for k, (a, b) in enumerate(zip(rows, rows[1:])):
            hue = SEAT if k == 4 else CHALK if k in (3, 5) else canvas(f).value(.78 if k in (0, 8) else 1)
            for j in range(4):
                face = (a[j], b[j], b[j+1], a[j+1])
                p.patch(face, hue)
                p.patch(face[::-1], hue.value(.76))
            for j in (0, -1):
                p.beam(a[j], b[j], .068, BELT)
        for a in (rows[0], rows[-1]):
            for v, u in zip(a, a[1:]):
                p.beam(u, v, .075, paint(f))
        for s in SIDES:
            crate(p, (-.65, s*.713, 0), (1.081, 1.124, .745), PLANK, OAK)
            crate(p, (-.68, s*.677, .77), (1.011, 1.093, .631), paint(f), WOOD, .021*s, True)
        drum(p, (.391, .884, 0), .318, 1.014, STEEL, SEAT)
        drum(p, (1.097, .728, 0), .32, 1.013, paint(f))
        crate(p, (.671, -.797, 0), (1.284, .891, .595), WOOD, OAK, -.116, True)
        if not p.distant:
            for k in range(3):
                sack(p, (.687, -.806+.049*k, .627+.208*k), 1.113, .58, .276, JUTE.value(1-.07*k), .083*k)


def tyre(p, centre, r=.499, rot=(0, 0, 0)):
    """Open centre so stacks, hanging fenders and tyres have a visible bore."""
    prof = [(.54, -.233), (.92, -.233), (1, -.157), (1, .157), (.92, .233), (.54, .233)]
    if p.distant:
        prof = [(.52, -.224), (1, -.224), (1, .224), (.52, .224)]
    with p.at(centre, rot):
        n = 9 if p.distant else 14
        rows = [p.points([(x, y, z*r) for x, y in ring(0, 0, radius*r, n)]) for radius, z in prof]
        for i, a in enumerate(rows):
            b = rows[i-1]
            for j in range(n):
                p.face([b[j-1], b[j], a[j], a[j-1]], RUBBER.value(.62 if i == 0 else 1.29 if i%2 else 1))


def gantry(p):
    """A yellow portal frames the vehicle bay. A travelling hoist hangs under the crossbar."""
    for s in SIDES:
        for t in SIDES:
            lo, hi = (1.756+t*.785, s*1.848, .079), (1.756+t*.044, s*1.848, 2.917)
            p.beam(lo, hi, .176, GOLD)
            p.box(lo, (.403, .284, .15), STEEL, .027)
            if not p.distant:
                for j in (1, 2):
                    u = j*.103
                    pt = tuple(a*(1-u)+b*u for a, b in zip(lo, hi))
                    p.box(pt, (.19, .185, .122), INK, rot=(0, -t*.258, 0))
        p.box((1.756, s*1.848, 1.194), (1.003, .142, .129), GOLD)
        p.box((1.756, s*1.848, 2.698), (.543, .255, .253), STEEL)
    p.box((1.756, 0, 2.989), (.273, 4.366, .247), GOLD, .038)
    for z in (2.867, 3.115):
        p.box((1.756, 0, z), (.395, 4.478, .064), GOLD.value(.77))
    with p.at((1.756, .42, 0)):
        p.box((0, 0, 2.851), (.511, .614, .397), STEEL, .058)
        p.cylinder((0, 0, 2.668), .193, .626, RED, 12, 'X', INK)
        for s in SIDES:
            p.cylinder((0, s*.094, 2.022), .023, 1.269, INK, 5)
        p.cylinder((0, 0, 1.396), .142, .168, GOLD, 10, 'X')
        if not p.distant:
            for i in range(7):
                a, b = pi*i/5, pi*(i+1)/5
                p.tube((0, .114*sin(a), 1.113+.126*cos(a)), (0, .114*sin(b), 1.113+.126*cos(b)),
                       .037, EDGE, 5)


def motor_pool(p):
    f = p.faction
    finish = paint(f)
    foundation(p, 5.934, 5.95, .138)
    with p.at((0, 0, .138)):
        gantry(p)
        # Recessed service bay with visible floor lanes and a bench, open on the east.
        p.box((-2.734, 0, 1.21), (.247, 5.704, 2.456), PLANK, .042)
        p.box((-1.153, 0, 2.412), (3.321, 5.689, .141), TAR)
        for s in SIDES:
            p.box((-1.123, s*2.697, 1.207), (3.369, .225, 2.441), PLANK, .047)
            p.box((-1.109, s*2.741, .38), (3.55, .253, .747), OAK)
            for x in (-2.73, -1.1, .493):
                h = 2.677+.183*x
                p.box((x, s*2.759, h*.5), (.203, .281, h), STEEL, .028)
            for x in (-1.943, -.338):
                window(p, (x, s*2.803, 1.492), .917, .667, s*pi/2, LIME)
            window(p, (-2.857, 1.428*s, 1.536), 1.941, .79, pi, LIME)
            p.box((.038, s*.923, .009), (5.041, .306, .03), SLATE)
            p.box((.038, s*1.149, .011), (5.046, .086, .028), GOLD)
            p.box((.484, s*2.616, 1.477), (.221, .238, 2.917), finish)
            p.beam((.464, s*2.631, 1.97), (.464, s*1.804, 2.874), .145, STEEL)
        p.box((.492, 0, 2.847), (.265, 5.557, .245), STEEL)
        p.box((.648, 0, 2.816), (.113, 5.723, .291), SEAT)
        with p.at((-1.11, 0, 2.748), (0, -.172, 0)):
            p.box((0, 0, 0), (3.617, 5.901, .13), finish, .044)
            p.box((1.381, 0, .076), (.756, 5.849, .044), SEAT)
            p.box((.961, 0, .087), (.068, 5.822, .048), CHALK)
            for s in SIDES:
                p.box((-.301, s*1.759, .09), (1.751, 1.075, .147), STEEL)
                p.box((-.301, s*1.759, .181), (1.605, .919, .064), GLINT)
                if not p.distant:
                    for j in range(-2, 3):
                        p.box((-.301+j*.28, s*1.759, .218), (.044, .947, .056), STEEL)
                    for j in range(1, 6):
                        p.box((-.301, s*j*.514, .065), (3.093, .044, .058), finish.value(1.477))
            emblem(p, (-.302, 0, .116), .857, (0, 0, pi/4))
        p.box((-2.179, 0, .835), (.815, 4.668, .121), WOOD, .022)
        for i in (-1, 0, 1):
            p.box((-2.179, i*1.912, .409), (.699, .259, .804), STEEL)
            if not p.distant:
                p.box((-2.121, i*1.489, 1.079), (.453, .776, .388), RED, .053)
                p.box((-2.117, i*1.489, 1.066), (.469, .784, .058), STEEL)
        for i in range(3):
            tyre(p, (.342, -1.958, .137+i*.249), .53)
        tyre(p, (1.624, -2.324, .49), .494, (1.198, 0, 0))
        drum(p, (.389, 2.038, 0), .353, 1.114, RED, CHALK)
        drum(p, (-.45, 2.038, 0), .358, 1.118, finish)


YARDS = {'motorpool': motor_pool, 'supplycache': cache, 'depot': depot}


def freight_yard(kind, faction, distant):
    p = Part(faction, distant=distant)
    YARDS[kind](p)
    return {'body': p}
