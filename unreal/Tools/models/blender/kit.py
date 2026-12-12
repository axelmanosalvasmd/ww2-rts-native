"""Shared shapes. All geometry is made at final size, in the local pivot's frame."""
from math import pi, sin, cos, tau
from geometry import (INK, STEEL, EDGE, PLANK, OAK, WOOD, CLOTH, ROPE, BELT, GOLD,
                      RED, CHALK, SIDES, SEAT, Finish, rect, ring)


def emblem(p, centre, radius, rotation=(0, 0, 0), faction=None):
    """Painted recognition marks in the same vocabulary as the faction portraits."""
    f = p.faction if faction is None else faction
    with p.at(centre, rotation, (radius, radius, 1)):
        def mark(points, h, c):
            p.patch([(x, y, h) for x, y in points], c)
        if f == 1:
            for z, c, a, b in ((.001, CHALK, 1, .32), (.004, INK, .98, .18)):
                mark([(-a, -b), (-b, -b), (-b, -a), (b, -a), (b, -b), (a, -b),
                      (a, b), (b, b), (b, a), (-b, a), (-b, b), (-a, b)], z, c)
        else:
            if f == 3:
                # A roundel keeps the British silhouette distinct in a 10-pixel roof.
                for r, c, h in ((1, CHALK, .001), (.88, Finish(0x233B54), .003),
                                 (.61, CHALK, .005), (.33, RED, .007)):
                    mark(ring(0, 0, r, 14), h, c)
                return
            for r, c, h in ([(1, CHALK, .001), (.79, RED, .004)] if f == 2 else
                            [(1, CHALK, .003)]):
                mark([(cos(i*pi/5) * k, sin(i*pi/5) * k)
                      for i, k in enumerate([r, r*.42]*5)], h, c)


def crate(p, base, size, wood=PLANK, band=OAK, angle=0, label=False):
    """Shipping crate. Interlocking cleats frame the face and lid even at an angle."""
    w, d, h = size
    with p.at(base, (0, 0, angle)):
        # Keep the square corners of the cheap silhouette inside the chamfer
        # even on a diagonal lift, where a corner can set the entire dock's bounds.
        side = .95 if p.distant else .96
        p.box((0, 0, h*.49), (w*side, d*side, h*.98), wood, .021)
        for s in SIDES:
            p.box((s*w*.36, 0, h), (.105*w, d, .055*h), band)
            if not p.distant:
                for t in SIDES:
                    p.box((s*w*.36, t*d*.48, h*.5), (.105*w, .055*d, h), band)
                p.box((s*.48*w, 0, .5*h), (.05*w, d*.12, h), band)
                for k in (1, 2):
                    p.box((0, s*d*.481, k*h/3), (.95*w, .006, .009), OAK.value(.48))
        if label:
            p.box((w*.07, 0, h*.985), (w*.31, d*.36, .012), CHALK)
            if not p.distant:
                p.box((.07*w, 0, h*.985+.01), (.20*w, d*.08, .01), RED)
        if not p.distant:
            p.beam((-.29*w, -.43*d, h*.99), (.29*w, .43*d, h*.99), .04, band, .08)


def drum(p, base, r=.29, h=.88, body=STEEL, stripe=GOLD):
    with p.at(base):
        n = 8 if p.distant else 12
        p.cylinder((0, 0, h/2), r, h, body, n, top=body.value(1.2))
        p.cylinder((0, 0, h*.68), r*1.018, h*.135, stripe, n)
        if not p.distant:
            for z in (.04, .32, .61, .98):
                p.cylinder((0, 0, z*h), r*1.035, h*.038, STEEL, n)
            p.cylinder((r*.59, 0, h+.009), r*.14, .023, EDGE, 6)


def bedding(p, centre, length, radius, cloth=CLOTH, axis='Y'):
    """Rolled canvas, puckered at the two cinch belts."""
    rot = {'Y': (-pi/2, 0, 0), 'X': (0, pi/2, 0), 'Z': (0, 0, 0)}[axis]
    with p.at(centre, rot):
        if p.distant:
            p.cylinder((0, 0, 0), radius, length, cloth, 6)
            return
        stations = [(-.5, .75), (-.425, 1), (-.33, .86), (-.28, .86),
                    (-.21, 1), (.19, 1), (.28, .86), (.33, .86), (.43, 1), (.5, .8)]
        p.stack([(z*length, ring(0, .025*radius*sin(z*11), r*radius, 8, .23))
                 for z, r in stations], cloth,
                bands=[cloth, cloth, BELT, cloth, cloth, cloth, BELT, cloth, cloth])
        p.box((0, .92*radius, 0), (radius*.44, radius*.14, length*.82), cloth.value(.76))
        for s in SIDES:
            p.cylinder((0, 0, s*.494*length), radius*.46, .02, cloth.value(.64), 8)


def pennant(p, base, height, length, width, angle=0, pole=OAK):
    """A double-sided, rolled fly with a pale hoist. Its top plane survives steep views."""
    with p.at(base, (0, 0, angle)):
        p.cylinder((0, 0, height*.5), .044, height, pole, 6)
        p.cylinder((0, 0, height), .068, .085, GOLD, 6)
        rows = []
        for u in (0, .09, .32, .57, .79, 1):
            y = sin(7*u)*.125*length
            z = height - .09 - width * (.18*u + .07*sin(5*u))
            rows.append([(u*length, y, z), (u*length, y+.21*width, z-width)])
        for i, (a, b) in enumerate(zip(rows, rows[1:])):
            c = CHALK if not i else SEAT.value(1.08)
            for face in ((a[0], b[0], b[1], a[1]), (a[1], b[1], b[0], a[0])):
                p.patch(face, c)


def sack(p, base, w, d, h, finish=CLOTH, angle=0):
    with p.at(base, (0, 0, angle)):
        p.stack([(z*h, rect(x*w, 0, w*s, d*s, d*.22)) for z, x, s in
                 [(0, 0, .84), (.42, 0, 1), (.80, .02, .94), (1, .03, .67)]], finish)
        if not p.distant:
            p.box((0, 0, .975*h), (w*.60, .035, .022), finish.value(.72))
