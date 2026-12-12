"""Field buildings. The skyline and the roof plan identify each job from above."""
from math import atan2, cos, hypot, pi, sin, sqrt, tau

from geometry import (Part, Finish, INK, STEEL, EDGE, RUBBER, PLANK, OAK, WOOD, CLOTH,
                      ROPE, BELT, GLASS, GLINT, STONE, CHALK, GOLD, RED, SEAT, SIDES,
                      paint, canvas, rect, ring)
from kit import emblem, crate, drum, bedding, pennant, sack

PLASTER = Finish(0xCBB692, 13)
TAR = Finish(0x423B32, 5)
SLATE = Finish(0x545D60, 3)
BRICK = Finish(0x9E533D, 13)
LIME = Finish(0xCDC4A9, 13)
LAMP = Finish(0xFFCA6A, -1)
JUTE = Finish(0xAA8F62, 6)


def foundation(p, width=5.9, depth=5.9, h=.2, origin=(0, 0, 0)):
    with p.at(origin):
        p.box((0, 0, h*.5), (width, depth, h), STONE.value(.78), .071)
        if not p.distant:
            for side in SIDES:
                for i in range(1, 4):
                    p.box((width*(i/4-.5), side*(depth*.5-.068), h*.59),
                          (.023, .15, h*.83), SLATE)


def window(p, centre, w=.89, h=.72, angle=0, trim=CHALK, glass=GLASS):
    """Face +X at zero yaw. Glazed upper light with a deep sill."""
    with p.at(centre, (0, 0, angle)):
        p.box((.031, 0, 0), (.105, w+.14, h+.145), trim)
        p.box((.097, 0, 0), (.034, w, h), glass)
        if not p.distant:
            p.box((.115, 0, .32*h), (.012, w-.025, .29*h), glass.value(1.74))
            p.box((.129, 0, .16*h), (.042, w, .036), trim)
            p.box((.129, 0, 0), (.036, .044, h+.014), trim)
            p.box((.112, 0, -.5*h-.053), (.198, w+.20, .07), trim.value(.83))
            p.box((.085, 0, .5*h+.09), (.191, w+.17, .055), TAR)


def door(p, base, w, h, wood=OAK, trim=WOOD, angle=0):
    with p.at(base, (0, 0, angle)):
        p.box((.018, 0, h/2), (.102, w+.22, h), trim)
        p.box((.083, 0, h/2), (.036, w, h), wood.value(.45))
        p.box((.063, 0, h+.042), (.153, w+.30, .105), trim)
        if not p.distant:
            for i in range(5):
                p.box((.108, (i-2)*w*.195, h*.49), (.04, w*.18, h*.96),
                      wood.value((.86, 1.04, 1.14, 1, .87)[i]))
            for s in SIDES:
                p.box((.137, 0, h*(.5+s*.332)), (.042, w*.991, .101), trim.value(.65))
                p.box((.174, -w*.358, h*(.5+s*.332)), (.026, w*.32, .059), STEEL)
            p.beam((.146, -.434*w, .18*h), (.146, .434*w, .82*h), .081, trim.value(.6))
            p.cylinder((.178, .393*w, h*.49), .047, .105, GOLD, 7, 'X')


def sandbags(p, centre, n, rows, angle=0, length=.663, finish=JUTE):
    with p.at(centre, (0, 0, angle)):
        for j in range(rows):
            m = n - j % 2
            for i in range(m):
                u = sin(13*i + 5*j)
                pt = ((i-(m-1)*.5)*length, .023*u, j*.207)
                if p.distant:
                    p.box((pt[0], pt[1], pt[2]+.116), (length*.965, .399, .218), finish.value(.92+.12*u))
                else:
                    sack(p, pt, length, .427, .251, finish.value(.951+.127*u), u*.057)


def roof_hip(p, height, pitch, w, d, cap_w, cap_d, finish):
    """Hipped roof, folded corners and standing seams."""
    low, high = rect(0, 0, w, d), rect(0, 0, cap_w, cap_d)
    p.stack([(height-.145, low), (height, low), (height+pitch, high)], finish,
            bands=[finish.value(.53), finish])
    if p.distant:
        return
    for i, (a, b) in enumerate(zip(low, high)):
        p.beam((*a, height+.005), (*b, height+pitch+.005), .086, finish.value(1.37))
        for j in range(1, int(w/.86)):
            u = j/int(w/.86)
            start = [v+(e-v)*u for v, e in zip(a, low[i-1])]
            end = [v+(e-v)*u for v, e in zip(b, high[i-1])]
            p.beam((*start, height+.005), (*end, height+pitch+.005), .025, finish.value(1.24))


def mast(p, origin, height):
    """Tapered signal tower with a pair of ceramic spreaders and drooping guy lines."""
    with p.at(origin):
        def tri(z):
            return [(x, y, z) for x, y in ring(0, 0, .407 - .244*z/(height-.78), 3, pi/6)]
        top = height-.78
        if p.distant:
            p.loft([tri(0), tri(top)], STEEL)
        else:
            for a, b in zip(tri(0), tri(top)):
                p.beam(a, b, .106, STEEL)
            for j in range(9):
                base, apex = tri(j*top/9), tri((j+1)*top/9)
                for k in range(3):
                    p.beam(apex[k], apex[k-1], .068, EDGE)
                    p.beam(base[k], apex[k-1 if j%2 else (k+1)%3], .067, STEEL)
            for x, y in ((.36, -3.63), (4.29, -.09)):
                p.tube((0, 0, top-.65), (x*.5, y*.5, top*.403), .017, INK, 5)
                p.tube((x*.5, y*.5, top*.403), (x, y, .21), .017, INK, 5)
        p.cylinder((0, 0, top+.211), .076, .878, STEEL, 7)
        for j in range(2):
            w = 1.44 - j*.36
            p.box((0, 0, top+.521*j), (.094, w, .096), STEEL)
            for s in SIDES:
                p.cylinder((0, s*w*.483, top+.054+.521*j), .054, .149, CHALK, 6)
        p.cylinder((0, 0, height-.061), .063, .124, RED, 8)


def headquarters(p):
    f = p.faction
    finish = paint(f)
    foundation(p)
    # An offset station leaves room for the mast and a weather porch.
    with p.at((-.137, -.104, .20)):
        p.box((0, 0, 1.19), (4.041, 4.056, 2.385), canvas(f), .043)
        p.box((0, 0, .406), (4.16, 4.16, .809), OAK)
        for s in SIDES:
            for t in SIDES:
                p.box((s*2.016, t*2.018, 1.21), (.19, .188, 2.433), finish.value(.76), .024)
            p.box((s*2.03, 0, .812), (.18, 4.245, .09), WOOD)
            p.box((0, s*2.028, .812), (4.246, .182, .09), WOOD)
            if not p.distant:
                for t in (-1, 0, 1):
                    p.box((0, s*2.08, .40+.201*t), (4.04, .036, .027), TAR)
                    p.box((s*2.08, 0, .40+.201*t), (.038, 4.04, .027), TAR)
                for t in SIDES:
                    p.box((t*.85, s*2.034, 1.628), (.078, .075, 1.569), OAK)
            window(p, (2.028, s*1.351, 1.49), .702, .716, trim=OAK)
            window(p, (-2.028, s*.914, 1.49), 1.231, .716, pi, OAK)
            window(p, (0, s*2.035, 1.49), 1.375, .839, s*pi/2, finish.value(.71))
        door(p, (2.05, 0, .045), 1.003, 1.966, finish, OAK)
        p.box((2.526, 0, .07), (.899, 1.319, .153), LIME, .044)
        for s in SIDES:
            p.box((2.707, s*.695, 1.11), (.112, .126, 2.22), OAK, .017)
            sandbags(p, (2.546, s*1.598, 0), 2, 3, pi/2)
        p.box((2.496, 0, 2.265), (1.086, 1.941, .101), finish, .021, (0, .19, 0))
        p.box((3.016, 0, 2.092), (.069, 1.948, .215), SEAT)
        p.box((0, 0, 2.388), (4.439, 4.441, .173), TAR)
        # A low fortified roof with an offset observation room, a broad
        # identification panel and a sandbag rim along the exposed terrace.
        p.stack([(2.446, rect(0, 0, 4.55, 4.55, .25)),
                 (2.690, rect(0, 0, 4.398, 4.398, .242))], finish, top=finish.value(1.24))
        with p.at((-.459, .318, 2.659)):
            p.box((0, 0, .478), (2.531, 2.465, .982), finish, .07)
            for t in SIDES:
                window(p, (t*1.256, 0, .527), 1.919, .484, pi if t < 0 else 0, STEEL)
                window(p, (0, t*1.228, .527), 2.012, .484, t*pi/2, STEEL)
            p.box((0, 0, 1.021), (2.911, 2.881, .193), INK, .049)
            p.box((0, 0, 1.154), (2.888, 2.851, .16), finish, .053)
            p.box((0, 0, 1.242), (1.873, 2.843, .047), SEAT, .012)
            for t in SIDES:
                p.box((t*1.015, 0, 1.243), (.085, 2.835, .038), CHALK)
            # The independent animated camp flag is centred on the model origin.
            # Keep its socket clear of the recognition mark on this offset roof.
            emblem(p, (-.264, .186, 1.279), .664, (0, 0, pi/2))
            p.cylinder((.596, -.214, 1.302), .239, .092, INK, 8)
            p.cylinder((.596, -.214, 1.397), .165, .182, STEEL, 8, top=EDGE)
            pennant(p, (-1.16, .976, 1.194), 2.186, 1.22, .475, -.155, pole=STEEL)
        sandbags(p, (1.858, .161, 2.679), 6, 2, pi/2, .604)
        sandbags(p, (.051, -1.852, 2.679), 6, 2, 0, .653)
        if not p.distant:
            bedding(p, (.43, 1.864, 2.89), 1.251, .218, canvas(f), 'X')
        # A supported and slightly sagging map canopy down one side.
        with p.at((.65, -2.024, 0)):
            for t in SIDES:
                p.cylinder((1.19*t, -.748, .99), .048, 1.964, STEEL, 6)
            pts = [(t, 2.232-.29*t-.069*sin(pi*t)) for t in (0, .3, .66, 1)]
            for (a, za), (b, zb) in zip(pts, pts[1:]):
                with p.at((0, -.433*(a+b), (za+zb)*.5), (atan2(za-zb, .866*(b-a)), 0, 0)):
                    p.box((0, 0, 0), (2.556, hypot(.866*(b-a), za-zb)+.007, .049), CLOTH)
            p.box((0, -.854, 1.881), (2.554, .054, .156), SEAT)
    mast(p, (-2.516, 2.219, .20), 6.982)
    crate(p, (-1.65, -2.55, .2), (.823, .622, .679), PLANK, WOOD, .06)
    drum(p, (-.83, -2.558, .2), .276, .795, finish)
    crate(p, (-2.467, -.752, .2), (.523, 1.03, .803), finish, STEEL)
    if not p.distant:
        # A table with a folded paper map, compass and a dispatch case.
        with p.at((.68, -2.546, .2)):
            p.box((0, 0, .721), (1.588, .673, .085), WOOD, .019)
            for s in SIDES:
                p.box((s*.584, 0, .361), (.097, .595, .695), OAK)
            p.box((-.075, 0, .779), (.826, .514, .02), CHALK, rot=(0, 0, -.082))
            p.box((.039, 0, .795), (.048, .493, .012), GLINT, rot=(0, 0, .377))
            p.box((.557, -.084, .866), (.281, .32, .187), BELT, .021)
            p.cylinder((-.546, -.061, .821), .076, .107, STEEL, 8, top=CHALK)


def field_station(kind, faction, distant=False):
    p = Part(faction, distant=distant)
    BUILDINGS[kind](p)
    return {'body': p}


def pitched_panel(p, centre, width, depth, slope, finish, ribs=0, trim=None):
    """Roof section in local XY, rising along +X."""
    with p.at(centre, (0, -slope, 0)):
        p.box((0, 0, 0), (width, depth, .121), finish, .027)
        if ribs and not p.distant:
            for i in range(1, ribs):
                p.box((0, depth*(i/ribs-.5), .069), (width, .039, .04), finish.value(1.32))
        if trim:
            for s in SIDES:
                p.box((0, s*(.5*depth-.037), .044), (width, .087, .134), trim)


def flute(p, base, height):
    with p.at(base):
        n = 7 if p.distant else 12
        p.cylinder((0, 0, height/2), .114, height, STEEL, n)
        p.cylinder((0, 0, height-.097), .147, .093, INK, n)
        p.cylinder((0, 0, height+.041), .188, .062, EDGE, n)
        for s in SIDES:
            p.box((0, s*.09, height-.012), (.048, .046, .113), INK)
        if not p.distant:
            p.cylinder((0, 0, height*.39), .158, .137, SLATE, n)
            p.cylinder((0, 0, .18), .224, .26, INK, n)


def barracks(p):
    """Arched billets. Rolled seams, twin vents and a stove pipe above the bunk windows."""
    f = p.faction
    finish = paint(f)
    foundation(p)
    with p.at((-.192, 0, .2)):
        n = 10 if p.distant else 18
        depth = 5.013
        height = (2.652, 2.537, 2.391, 2.546)[f]

        def arch(x, r=0):
            return [(x, cos(pi*i/n)*(2.364+r), sin(pi*i/n)*(height+r)) for i in range(n+1)]

        p.loft([arch(-depth*.5), arch(depth*.5)], finish, top=PLANK, bottom=PLANK)
        # Raised piping follows the roof section, with continuous joins along the eaves.
        def hoop(x, width, c, offset=.055):
            p.loft([[(x+width, y, z), (x+width, v, w), (x-width, v, w), (x-width, y, z)]
                    for (_, y, z), (_, v, w) in zip(arch(x, -.009), arch(x, offset))], c)
        for s in SIDES:
            hoop(s*depth*.5, .076, finish.value(.62), .086)
            p.box((0, s*2.356, .144), (depth+.172, .148, .287), STEEL, .03)
            for t in SIDES:
                window(p, (s*2.508, t*1.376, 1.177), .696, .634,
                       pi if s < 0 else 0, trim=LIME)
            if not p.distant:
                for i in range(1, 17):
                    y = (i-8.5)*.271
                    h = height*sqrt(1-(abs(y)/2.345)**2)
                    p.box((s*2.509, y, h*.478), (.03, .021, h*.954), OAK)
                for j in range(1, 5):
                    p.box((s*2.539, 0, 2.144+j*.064), (.066, .56-j*.033, .044), INK)
        for i in range(-2, 3):
            if i != 1 and not p.distant:
                hoop(.886*i, .031, finish.value(1.42))
        hoop(.904, .429, SEAT, .043)
        for s in SIDES:
            hoop(.904+s*.467, .036, CHALK, .058)
        door(p, (2.537, 0, .048), 1.032, 1.877, finish, TAR)
        p.box((2.849, 0, .083), (.568, 1.422, .152), LIME, .041)
        pitched_panel(p, (2.824, 0, 2.082), .661, 1.693, -.22, finish, trim=STEEL)
        p.box((3.136, 0, 1.929), (.088, 1.709, .171), SEAT)
        flute(p, (-1.367, .932, height-.328), 1.033)
        for x in (-1.322, -.414):
            p.cylinder((x, 0, height+.072), .257, .232, INK, 8)
            p.stack([(height+.154, ring(x, 0, .344, 8)), (height+.306, ring(x, 0, .119, 8))],
                    finish.value(1.37))
        # A high-contrast roof badge over the entrance. Keep the outside ring tangent.
        p.cylinder((1.869, 0, height-.015), .531, .094, finish.value(.79), 12)
        emblem(p, (1.869, 0, height+.041), .45, (0, 0, pi/2))
        for s in SIDES:
            for i in (-1, 0, 1):
                x = 1.75*i-.051
                p.box((x, s*2.075, .964), (1.12, .527, .901), finish.value(.65))
                window(p, (x, s*2.335, .966), .911, .601, s*pi/2, trim=finish.value(1.61))
                p.box((x, s*2.172, 1.423), (1.304, .703, .084), finish, .022, (-s*.195, 0, 0))
        crate(p, (2.811, -1.89, 0), (.494, .812, .557), finish, OAK)
        if not p.distant:
            bedding(p, (2.824, -1.934, .687), .693, .132)
            for t in SIDES:
                p.beam((2.558, t*.73, 1.56), (3.073, t*.73, 1.954), .075, OAK)
            # Boot cleaning bench.
            p.box((.687, -2.699, .477), (2.314, .371, .089), WOOD, .027)
            for x in (-.242, 1.586):
                p.box((x, -2.699, .23), (.137, .326, .443), OAK)


def workshop(p):
    """Brick works, glazed north lights, weathered chimney and a loading apron."""
    f = p.faction
    finish = paint(f)
    brick = Finish(0x937253, 13) if f == 2 else BRICK.value((1.13, .89, 1, .78)[f])
    foundation(p, 5.6, 5.981)
    with p.at((-.477, 0, .2)):
        p.box((0, 0, 1.296), (3.987, 5.113, 2.591), brick, .067)
        p.box((0, 0, .283), (4.067, 5.192, .551), STONE, .03)
        p.box((0, 0, 2.482), (4.112, 5.24, .209), LIME)
        n = (2, 3, 2, 2)[f]
        span = 4.02/n
        rise = (.923, .855, 1.047, .795)[f]
        for i in range(n):
            x = -2.01+i*span
            y = x+span*.779
            profile = [(x, 2.535), (x+span, 2.535), (y, 2.62+rise), (x, 2.62)]
            p.loft([[(u, v, z) for u, z in profile[::-1]] for v in (-2.564, 2.564)], brick)
            pitch = atan2(rise, y-x)
            length = hypot(rise, y-x)
            pitched_panel(p, ((x+y)*.5, 0, 2.643+rise*.5), length+.176, 5.578, pitch,
                          finish.value(1.11), ribs=9, trim=finish.value(.69))
            with p.at((y+span*.116, 0, 2.625+rise*.5), (0, atan2(rise, span*.221), 0)):
                glass_w = hypot(rise, span*.221)
                p.box((0, 0, 0), (glass_w, 5.023, .088), GLINT.value(.81))
                for t in SIDES:
                    p.box((t*(glass_w*.5-.011), 0, .038), (.099, 5.316, .106), STEEL)
                if not p.distant:
                    for j in range(9):
                        p.box((0, (j-4)*.617, .071), (glass_w, .059, .059), STEEL)
                    p.box((0, 0, .059), (.05, 5.051, .051), STEEL)
            p.box((y, 0, 2.708+rise), (.291, 5.641, .214), SEAT, .034)
            # A broad stripe crosses each opaque roof plane. It stays visible
            # when the glazing and the loading doors face away from the camera.
            with p.at(((x+y)*.5, .765, 2.643+rise*.5), (0, -pitch, 0)):
                p.box((0, 0, .091), (length+.143, .845, .036), SEAT)
                for s in SIDES:
                    p.box((0, s*.443, .094), (length+.149, .052, .034), CHALK)
        for s in SIDES:
            for i in (-1, 0, 1):
                window(p, (1.316*i, 2.563*s, 1.437), .888, 1.092, s*pi/2, trim=LIME)
            for j in range(4):
                p.box(((j-1.5)*1.314, 2.559*s, 1.311), (.216, .24, 2.58), brick.value(.77), .023)
            door(p, (2.022, s*.614, .012), 1.155, 2.148, finish, STEEL)
            window(p, (2, s*1.912, 1.477), .646, .949, trim=LIME)
            if not p.distant:
                for i in range(6):
                    for j in range(3):
                        z = .773+.29*i
                        x = -1.77+1.31*j+.143*(i%2)
                        p.box((x, s*2.565, z), (.282, .024, .119),
                              brick.value(1.33 if (i+j)%2 else .775))
        pitched_panel(p, (2.53, 0, 2.443), 1.217, 3.018, -.197, SEAT, 5, EDGE)
        p.box((3.121, 0, 2.231), (.105, 3.034, .236), SEAT)
        for s in SIDES:
            p.box((2.993, s*1.411, 1.186), (.122, .115, 2.363), STEEL)
            p.box((2.993, s*1.411, .286), (.168, .161, .533), GOLD)
        with p.at((-1.371, 1.768, 0)):
            p.stack([(2.457, ring(0, 0, .547, 10)), (4.07, ring(0, 0, .394, 10))], brick)
            p.cylinder((0, 0, 4.149), .486, .22, TAR, 10)
            p.cylinder((0, 0, 4.288), .499, .096, LIME, 10, top=INK)
            for z in (3.671, 3.887):
                p.cylinder((0, 0, z), .451, .079, STEEL, 10)
        # Insignia plate stands proud of the raised seams.
        with p.at((x+(y-x)*.48, -1.146, 2.758+.48*rise), (0, -pitch, 0)):
            badge = .55 if n == 2 else .447
            p.box((0, 0, .016), (2.11*badge, 2.22*badge, .051), finish.value(.86), .013)
            emblem(p, (0, 0, .054), badge)
        for t in SIDES:
            window(p, (-2.007, t*1.503, 1.462), 1.473, .89, pi, LIME)
        door(p, (-2.032, 0, .017), .904, 1.96, OAK, STEEL, pi)
        if not p.distant:
            for t in SIDES:
                p.cylinder((-2.114, t*2.385, 1.206), .069, 2.36, SLATE, 7)
                for z in (.473, 1.81):
                    p.box((-2.069, t*2.385, z), (.258, .164, .079), STEEL)
        crate(p, (2.672, -2.034, 0), (.936, .778, .691), PLANK, WOOD, -.059)
        drum(p, (2.814, 2.062, 0), .315, .924, finish)
        if not p.distant:
            crate(p, (2.702, -2.006, .72), (.721, .54, .404), finish, STEEL, .04, True)
            drum(p, (2.347, 2.473, 0), .231, .751, STEEL, RED)


BUILDINGS = {'hq': headquarters, 'barracks': barracks, 'armory': workshop}
