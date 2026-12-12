"""Road transport. A unit's role is in its load, its faction is in its profile."""
from math import pi, tau, cos, sin
from geometry import (Part, Finish, INK, STEEL, EDGE, RUBBER, PLANK, OAK, WOOD,
                      BELT, GLASS, GLINT, CHALK, GOLD, SEAT, SIDES, paint, canvas, rect, ring)
from kit import emblem, bedding


def road_wheel(p, centre, r, s, metal, spare=False):
    """Lathed sidewalls, recessed hubs, individual chevrons. One centre for the whole tyre."""
    with p.at(centre, (-pi/2*s, 0, 0)):
        with p.axle((0, 0, 0), 0 if spare else r):
            if p.distant:
                p.cylinder((0, 0, 0), r, .298, RUBBER, 10)
                p.cylinder((0, 0, .15), r*.51, .03, metal, 8)
                return
            section = [(-.145, .86), (-.11, .96), (.11, .96), (.152, .87), (.16, .65),
                       (.15, .54), (.174, .51), (.174, .445), (.147, .415), (.15, .31),
                       (.21, .24), (.222, .19)]
            p.stack([(z, ring(0, 0, radius*r, 16, pi/16)) for z, radius in section], RUBBER,
                    bands=[RUBBER, RUBBER.value(.78), RUBBER, RUBBER.value(1.15), INK,
                           metal, EDGE, metal.value(.7), metal.value(.6), metal, metal.value(1.4)],
                    top=STEEL)
            for i in range(16):
                with p.at(rot=(0, 0, tau*i/16)):
                    p.box((r*.964, 0, 0), (.055, .075, .229), RUBBER.value(1.29),
                          rot=((1 if i%2 else -1)*.27, 0, 0))
            for i in range(6):
                with p.at(rot=(0, 0, tau*i/6)):
                    p.cylinder((.343*r, 0, .157), .019, .031, EDGE, 5)


def fender(p, x, s, r, metal):
    with p.at((x, s*.783, r)):
        n = 4 if p.distant else 8
        # Roll the wing over the front wheel, with a separate folded outer lip.
        profile = []
        for i in range(n+1):
            a = -.13 + 2.80*i/n
            profile.append([(cos(a)*(r+t), y, sin(a)*(r+t))
                            for y, t in [(-.245, .035), (.245, .035), (.245, .106), (-.245, .106)]])
        p.loft([row[::-1] for row in profile], metal)
        if not p.distant:
            for a, b in zip(profile, profile[1:]):
                p.beam((a[2][0], s*.245, a[2][2]), (b[2][0], s*.245, b[2][2]), .035, metal.value(1.43))
        p.box((-.483, 0, .074), (.034, .406, .52), RUBBER, rot=(0, -.17, 0))


def cab(p, front, rear, top, width, metal, coe):
    f = p.faction
    mid, deep = (rear+front)*.5, front-rear
    sill = 1.47 if coe else 1.43
    rake = (.13, .20, .055, -.023)[f]
    cut = (.145, .10, .07, .19)[f]
    p.stack([(.69, rect(mid, 0, deep-.04, width-.16, cut)),
             (.95, rect(mid, 0, deep, width, cut)),
             (sill, rect(mid, 0, deep, width, cut))], metal)
    # The dark window band is a single shaped volume behind the pillars.
    lower = rect(mid, 0, deep-.04, width-.055, cut)
    upper = rect(mid-.5*rake, 0, deep-rake-.04, width-.13, cut)
    p.stack([(sill-.01, lower), (top, upper)], GLASS)
    p.stack([(top-.015, rect(mid-rake*.5, 0, deep-rake+.133, width+.10, cut)),
             (top+.047, rect(mid-rake*.5, 0, deep-rake+.13, width+.08, cut)),
             (top+.135, rect(mid-rake*.5, 0, deep-rake-.12, width-.15, cut))],
            metal, bands=[metal.value(.5), metal.value(1.25)])
    p.beam((front, 0, sill), (front-rake, 0, top), .055, metal)
    for s in SIDES:
        y = s*width*.5
        p.beam((front-.07, y-.054*s, sill), (front-rake-.072, y-.087*s, top), .108, metal)
        p.beam((rear+.085, y-.045*s, sill), (rear+.085, y-.077*s, top), .135, metal)
        if not p.distant:
            p.box((mid, y, 1.15), (deep-.22, .028, .58), metal.value(.72), .012)
            p.box((mid, y+s*.018, 1.15), (deep-.26, .026, .54), metal, .011)
            p.box((rear+.262, y+.05*s, 1.35), (.14, .051, .029), EDGE)
            p.beam((front-.16, y, 1.39), (front-.10, s*1.028, 1.705), .049, STEEL)
            p.box((front-.10, s*1.027, 1.75), (.074, .123, .17), metal, .011)
            p.box((front-.132, s*1.027, 1.75), (.011, .08, .116), GLINT)
            if not coe:
                p.box((mid-.08, s*.83, .619), (deep-.07, .36, .076), STEEL, .029)
            p.beam((front-.027, s*.1, sill+.048), (front-rake*.54, s*.48, sill+.25), .019, INK)
            p.beam((front-rake*.64, s*.34, sill+.30), (front-rake*.31, s*.56, sill+.17), .024, INK)
        if not coe:
            emblem(p, (mid, y+s*.035, 1.116), .231, (-s*pi/2, -pi/2, 0))
    if f in (1, 3):
        with p.at((mid-rake*.5, 0, top+.14)):
            p.box((0, 0, .023), (.65, 1.22, .076), metal.value(.71), .033)
            emblem(p, (0, 0, .064), .296)
    else:
        emblem(p, (mid-rake*.5, 0, top+.14), .41)
    if f == 3:
        for s in SIDES:
            p.box((mid, .68*s, top+.158), (.85, .04, .047), metal.value(.78))


def nose(p, cab_front, metal, coe):
    f = p.faction
    radiator = 2.421 if not coe else cab_front+.044
    if not coe:
        deep = radiator-cab_front+.072
        mid = radiator-deep*.5
        w = (1.15, .99, .90, 1.1)[f]
        p.stack([(.677, rect(mid, 0, deep, w, .111)),
                 (1.253, rect(mid, 0, deep, w, .111)),
                 (1.369, rect(mid, 0, deep-.055, w-.15, .13))], metal, bands=[metal, metal.value(1.28)])
        p.box((mid, 0, 1.38), (deep-.1, .044, .026), metal.value(1.54))
        if not p.distant:
            for s in SIDES:
                for i in range(6):
                    p.box((cab_front+.18+i*.072, s*w*.501, 1.122), (.034, .025, .172),
                          metal.value(.38), rot=(0, .18, 0))
    gw = (1.01, .859, .79, 1.197)[f]
    p.box((radiator, 0, 1.002), (.118, gw+.06, .721), metal.value(1.28), .047)
    p.box((radiator+.064, 0, 1.012), (.03, gw, .608), INK, .015)
    if not p.distant:
        if f in (0, 2):
            for i in range(-5, 6):
                p.box((radiator+.083, i*gw*.083, 1.014), (.041, .033, .589), metal)
        else:
            for i in range(-3, 4):
                p.box((radiator+.081, 0, 1.015+i*.083), (.036, gw, .031), metal)
            p.box((radiator+.098, 0, 1.005), (.032, .039, .633), EDGE)
        p.box((radiator+.106, 0, 1.17), (.029, .199, .073), GOLD)
    for s in SIDES:
        x, y = radiator-.103, s*(.74 if not coe else .786)
        p.cylinder((x, y, 1.118), .129, .207, metal, 10, 'X', EDGE)
        p.cylinder((x+.112, y, 1.118), .098, .028, Finish(0xFFE2A1, -1), 10, 'X')
        p.box((x, y, 1.004), (.1, .084, .132), STEEL)
        p.box((2.52, s*.84, .553), (.127, .188, .154), CHALK, .018)
    p.box((2.51, 0, .555), (.15, 2.02, .167), STEEL, .021)
    if not p.distant:
        p.box((2.597, .32, .56), (.022, .41, .091), INK)
        for i in range(5):
            p.box((2.612, .20+i*.058, .56), (.009, .025, .057), CHALK)


def tilt(p, start, end):
    """A canvas top stretched between bows. Build the seat stripe into the cloth."""
    f = p.faction
    h = (2.582, 2.526, 2.481, 2.57)[f]
    profile = [
        [(.924, 1.41), (.95, 1.81), (.923, 2.065), (.776, 2.316), (.536, 2.471), (.26, 2.55)],
        [(.928, 1.45), (.943, 1.94), (.904, 2.302), (.759, 2.446), (.32, 2.502)],
        [(.92, 1.46), (.92, 1.88), (.829, 2.079), (.49, 2.235)],
        [(.923, 1.48), (.951, 1.94), (.939, 2.224), (.827, 2.435), (.54, 2.509)]
    ][f]
    if p.distant:
        profile = [profile[0], profile[2], profile[-1]]
    section = profile + [(0, h)] + [(-y, z) for y, z in reversed(profile)]
    count = (4, 3, 4, 5)[f]
    step = (end-start)/count
    cloth = canvas(f)
    def bow(x, sag=0, offset=0):
        return [(x, y*(1+offset-.032*sag), z + offset - sag*(.049+.015*cos(y*9)))
                for y, z in section]
    rows, bands = [], []
    for i in range(count):
        x = start+i*step
        stripe = i == count-2
        for u, sag, c in [(0, 0, cloth), (.060, .015, cloth.value(1.27)), (.127, .29, CHALK if stripe else cloth.value(.97)),
                          (.5, 1, SEAT if stripe else cloth), (.875, .32, SEAT if stripe else cloth.value(.94)),
                          (.941, .14, CHALK if stripe else cloth.value(.82)), (1, 0, cloth.value(1.16))]:
            if u == 0 and i:
                continue
            if p.distant and not stripe and u not in (0, .5, 1):
                continue
            rows.append(bow(x+u*step, sag))
            if len(rows) > 1:
                bands.append(c)
    p.loft(rows, cloth, bands=bands, bottom=cloth.value(.69))
    for s in SIDES:
        p.box(((start+end)*.5, s*.935, 1.461), (end-start+.03, .073, .085), cloth.value(.66))
    if not p.distant:
        for i in range(count+1):
            x = start + step*i
            section_i = bow(x, 0, .014)
            for a, b in zip(section_i, section_i[1:]):
                p.patch([(x-.024, *a[1:]), (x-.024, *b[1:]), (x+.024, *b[1:]), (x+.024, *a[1:])],
                        cloth.value(.60) if i not in (0, count) else BELT)
            for s in SIDES:
                p.beam((x, s*.949, 1.61), (x, s*.989, 1.12), .043, BELT)
                p.box((x, s*.986, 1.325), (.067, .022, .053), EDGE)
                if i < count:
                    # Tie the hem into a low brass eye on the gunwale.
                    for t in SIDES:
                        p.tube((x+.5*step, s*.984, 1.35), (x+(.5+.20*t)*step, s*.925, 1.627),
                               .012, cloth.value(1.51), 5)
                    p.box((x+.5*step, s*.977, 1.35), (.057, .066, .049), GOLD)
        for s in SIDES:
            p.box((start-.024, s*.68, 1.894), (.035, .068, .78), BELT)
        p.box((start-.015, 0, 1.83), (.021, 1.185, .514), INK, .01)
        bedding(p, (start-.072, 0, 2.111), 1.31, .091, cloth)


def road_transport(kind, faction, distant=False):
    p = Part(faction, distant=distant)
    f, cargo = faction, kind == 'truck'
    metal = paint(f)
    coe = f == 3
    rear = (.204, .293, .118, .861)[f]
    front = (1.393, 1.529, 1.202, 2.335)[f]
    width = (1.68, 1.647, 1.522, 1.803)[f]
    top = (2.018, 2.055, 2.003, 2.168)[f]
    xfront = (1.838, 1.81, 1.826, 1.731)[f]
    wheels = ([-2.098, -1.084], [-1.701], [-2.063, -1.099], [-1.58])[f] + [xfront]
    r = (.449, .493, .431, .5)[f]
    start, end = -2.745, rear-.135
    mid, length = (end+start)/2, end-start
    # Ladder chassis and axles below the bed.
    p.box((-.071, 0, .664), (5.18, 1.053, .231), INK, .052)
    for x in wheels:
        p.cylinder((x, 0, r), .105, 1.69, STEEL, 8, 'Y')
        for s in SIDES:
            road_wheel(p, (x, s*.817, r), r, s, metal)
    for s in SIDES:
        if not coe:
            fender(p, xfront, s, r, metal)
        else:
            p.box((xfront, s*.857, 1.049), (1.184, .311, .088), metal, .039)
        p.box((-.03, s*.731, .596), (.813, .392, .533), metal.value(.77), .073)
        for x in (-.274, .216):
            p.box((x, s*.741, .596), (.069, .41, .55), STEEL, .023)
        p.box((-2.59, s*.771, .621), (.075, .445, .551), RUBBER)
        p.box((mid, s*.856, 1.05), (length, .204, .108), metal.value(.74), .024)
        p.box((start-.017, s*.778, .916), (.122, .18, .096), GOLD, .025)
    cab(p, front, rear, top, width, metal, coe)
    nose(p, front, metal, coe)
    p.box((mid, 0, .998), (length+.074, 1.949, .128), metal.value(.6), .026)
    p.box((mid, 0, 1.06), (length-.033, 1.823, .06), OAK)
    timber = (metal.value(.83), OAK, PLANK, metal.value(.91))[f]
    rows = 3 if cargo else 4
    for j in range(rows):
        z = 1.14 + j*.165
        mat = timber.value((.96, 1.16, .84, 1.03)[j])
        for s in SIDES:
            p.box((mid, s*.918, z), (length, .067, .149), mat)
            p.box((mid+s*(length*.5-.04), 0, z), (.064, 1.79, .15), mat)
    for s in SIDES:
        p.box((mid, s*.928, 1.07+rows*.165), (length+.025, .104, .052), metal.value(1.34))
        for j in range(4):
            p.box((start+.057+j*(length-.114)/3, s*.954, 1.053+.08*rows), (.074, .073, .11+rows*.162), metal)
    for s in SIDES:
        p.box((start-.012, s*.587, 1.047+.08*rows), (.082, .084, .07+rows*.165), metal)
        if not distant:
            p.cylinder((start-.067, s*.587, 1.085), .046, .237, STEEL, 8, 'Y')
            p.box((start-.061, s*.587, 1.029+rows*.165), (.029, .132, .069), EDGE)
    if cargo:
        tilt(p, start, end)
        # A short bar on either side of the cab badge still shows when the
        # canvas folds into the silhouette of a vehicle behind this one.
        for s in SIDES:
            p.box(((front+rear)/2-.042, s*(width/2-.224), top+.157),
                  (.702, .171, .036), SEAT, .009)
    else:
        # A short seat-colour panel behind the cab remains visible over the open bed.
        p.box((end-.237, 0, 2.004), (.454, 1.836, .105), metal, .032)
        p.box((end-.222, 0, 2.058), (.411, 1.776, .025), SEAT)
        for s in SIDES:
            p.box((end-.211, s*.789, 2.075), (.39, .049, .018), CHALK)
        # The passenger type has a clear open centre aisle and longitudinal benches.
        for s in SIDES:
            p.box((mid, .619*s, 1.414), (length-.22, .49, .127), WOOD.value(1.38), .037)
            p.box((mid, .872*s, 1.714), (length-.139, .091, .39), PLANK)
            p.box((mid, .882*s, 1.947), (length-.072, .236, .116), SEAT, .019)
            for i in range(3):
                p.box((mid+(i-1)*length*.339, s*.637, 1.216), (.094, .363, .31), OAK)
        bedding(p, (end-.586, 0, 1.796), 1.61, .151, canvas(f))
        for x in (start+.18, end-.22):
            for s in SIDES:
                p.beam((x, s*.894, 1.605), (x, s*.888, 2.159), .104, metal)
                p.beam((x, s*.888, 2.159), (x, s*.614, 2.459), .104, metal)
                p.beam((x, s*.614, 2.459), (x, 0, 2.591), .104, metal)
    return {'hull': p}
