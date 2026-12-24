from kit import *


def half_label(c, x, y, r, deg):
    c.disc(x, y, r, 1)
    c.sector(x, y, 0, r - LINE, deg, deg + 180, 0)


def sun_face(c, deg):
    ink = lambda pts, a: c.poly(turn(pts, deg, 18, 18), a)
    oval = lambda x, y, rx, ry, to=48: [(x + rx * cos(pi * i / 24), y + ry * sin(pi * i / 24)) for i in range(to)]
    ink([(r * sin(pi * i / 8), -r * cos(pi * i / 8)) for i in range(16) for r in (3.85 if i % 2 else 5.8,)], 1)
    for x in (-1.5, 1.5):
        ink(oval(x, -1.2, 0.55, 1.05), 0)
        lash = turn([(x - 0.3, -1.8), (x - 0.62, -2.43)], deg, 18, 18)
        c.line(*lash[0], *lash[1], 0.35, 0)
    ink(oval(0, 0.1, 0.32, 0.32), 0)
    ink(oval(0, 1, 1.9, 1, 25), 0)


def iidx(c, t, n):
    c.round_part(18, 18, 18, 0)
    c.round_part(18, 18, 14, 0)
    sun_face(c, (-1 if t // 6 % 2 else 1) * (24, 40, 27, 15, 6, 1)[t % 6])
    for i in range(7):
        c.rect(40 + 6 * i, 1 if i % 2 else 20, 8, 15, tone(hit(t, n, (2 * i, (24 - 2 * i) % n))), 1)


def popn(c, t, n):
    for i in range(9):
        c.round_part(7 + 10 * i, 8 if i % 2 else 27, 7, hit(t, n, (i, 16 - i)))


def sdvx(c, t, n):
    left = 150 * (coast(t, 9) if t < 12 else 1 - coast(t - 12, 9))
    right = -150 * (coast((t - 6) % n, 9) if 6 <= t < 18 else 1 - coast((t - 18) % n, 9))
    for x, a in ((6, left), (67, right)):
        c.round_part(x, 7, 6, 0)
        c.sector(x, 7, 3.4, 7, a - 38, a + 38, 0)
        c.disc(x, 7, 2.5, 1)
    for i, at in enumerate(((0, 9, 18), (3, 15, 21), (6, 12, 21), (3, 9, 18))):
        c.rect_part(11.5 + 13 * i, 15, 10, 10, hit(t, n, at), 2)
    for x, at in ((18.5, (0, 1, 2, 3, 4, 5)), (44.5, (12, 13, 14, 15, 16, 17))):
        c.rect_part(x, 29, 9, 6, hit(t, n, at), 2)
    c.rect(33.5, 2, 6, 6, REST, 1)


PAWS = {4: (1, 3, 6, 9, 11, 14), 9: (2, 4, 7, 10, 12, 15), 19: (2, 4, 7, 10, 12, 15), 24: (1, 3, 6, 9, 11, 14)}


def jubeat(c, t, n):
    for i in range(16):
        x, y = 1 + 9 * (i % 4), 1 + 9 * (i // 4)
        ages = [(t - h + 4) % n - 4 for h, paw in PAWS.items() if i + 1 in paw]
        c.rect(x, y, 7, 7, REST, 1.5)
        c.rect(x + 2, y + 2, 3, 3, 0)
        for age in ages:
            if -3 <= age < 0:
                w = 7 + 2 * age
                c.rect(x + (7 - w) / 2, y + (7 - w) / 2, w, w, 1, 0.5)
            elif 0 <= age < 4:
                c.rect(x, y, 7, 7, (1, 0.9, 0.75, 0.6)[age], 1.5)


GF_BODY = smooth([
    (0.6, 0), (4, 0.3), (7.9, 1.1), (11.2, 3.2), (12.85, 8.3), (12, 12.3), (10.3, 16.4), (9.1, 21), (10.3, 24.6), (10.9, 28.6), (10, 30.7), (8.4, 30.7), (7.3, 28.6), (5.6, 27.2),
    (2.4, 27.1), (-2.4, 30.2), (-5.7, 30.7), (-7.1, 32.7), (-8.2, 36.2), (-9.9, 35.9), (-10.9, 32.7), (-10.8, 29.7), (-10, 26.6), (-9, 22.5), (-9.6, 18.4), (-11.3, 14.4), (-12.55, 10.3), (-12.45, 6.2),
    (-10.5, 3.2), (-6.3, 1.1), (-3, 0.3),
], 6)
GF_HEAD = [
    (-2.4, 62.4), (2.4, 62.4), (2.4, 64.3), (2.75, 65.3), (3.35, 66.3), (4, 67.4), (4.2, 68.4), (3.9, 70.4), (3.35, 72.5), (3.05, 74.5), (3.35, 76.5), (4, 77.6), (3.8, 78.6), (1.15, 78.6),
    (0.1, 77.6), (-0.2, 76.5), (-0.85, 74.5), (-1.5, 72.5), (-2.2, 70.4), (-2.75, 68.4), (-3.15, 67.4), (-3.45, 66.3), (-3.05, 65.3), (-2.5, 64.3),
]


def gf(c, t, n):
    lift = (0, 0, 0, 0, 0, 0, 0, 0, 0, -2.5, -6, -8.5, -9.5, -9, -6.5, -2.5)[t]
    at = lambda pts: turn([(v * 1.2 - 20, u * 1.2) for u, v in pts], lift, 21, 19)
    box = lambda v0, v1, u: at([(-u, v0), (-u, v1), (u, v1), (u, v0)])
    c.poly(at(GF_BODY), 1)
    c.poly(box(25.4, 63, 2.5), 1)
    c.poly(at(GF_HEAD), 1)
    c.poly(box(24.17, 25.83, 2.5), 0)
    held = [(0,), (0,), (1,), (1,), (0, 2), (0, 2), (1, 3), (1, 3)] + [(0, 2, 4)] * 7 + [()]
    for i in range(5):
        v = 59.17 - 2.5 * i
        c.poly(box(v - 0.833, v + 0.833, 2.5 if i in held[t] else 0.833), 0)
    pick = (0.833, 0, -0.833, 0)[t % 4]
    c.poly(box(12.5, 21.667, 2.5), 0)
    c.poly(at([(pick - 0.833, 14.167), (pick - 0.833, 20), (pick + 0.833, 20), (pick + 0.833, 14.167)]), 1)


def dm(c, t, n):
    th, k = radians(30), 0.47

    def plane(x, y, f, tilt, yaw):
        a, w = radians(tilt), radians(yaw)

        def put(p, q):
            u, b = p * cos(w) - q * sin(w), p * sin(w) + q * cos(w)
            fy, yy = f + b * cos(a), y + b * sin(a)
            return 31 + (x + u) * k, 82.5 - (yy * cos(th) + fy * sin(th)) * k

        return put

    at = {"hh": (3, 6, 9), "sn": (3, 9), "ht": (12, 13), "lt": (15, 16), "ft": (18, 19), "lc": (0,), "rc": (21,), "bass": (0, 6, 12, 18, 21), "left": (3, 9, 15)}
    for name, x, f, yaw in (("left", -30, 74, 20), ("bass", 5.5, 82, -4)):
        v = hit(t, n, at[name])
        put = plane(x, 67, f, 23 - 9 * v, yaw)
        c.poly([put(-3.7, 0), put(3.7, 0), put(7.2, 19), put(5, 22.6), put(-5, 22.6), put(-7.2, 19)], tone(v))
    for name, x, y, f, tilt, yaw in (("lc", -48.7, 122, 123.7, 41.4, 38), ("rc", 54.7, 122, 133.5, 34.4, -38.6), ("hh", -52.5, 101.7, 99.9, 24, 50.8)):
        v = hit(t, n, at[name])
        d = min((t - h) % n for h in at[name])
        put = plane(x, y, f, tilt + 13 * cos(d * 1.3) * max(0, 1 - d / 7), yaw)
        fan = lambda r0, r1, half: [put(r1 * sin(radians(half * i / 12)), -r1 * cos(radians(half * i / 12))) for i in range(-12, 13)] + [put(r0 * sin(radians(half * i / 12)), -r0 * cos(radians(half * i / 12))) for i in range(12, -13, -1)]
        c.poly(fan(1.5, 24.5, 56), 0)
        c.poly(fan(5.5, 21.1, 50), 1)
        if v < 1:
            line = 4.2 * (1 + 0.8 * v)
            c.poly(fan(5.5 + line, 21.1 - line, 38 - 12 * v), 0)
    disc = lambda put, r: [put(r * cos(i * pi / 36), r * sin(i * pi / 36)) for i in range(72)]
    for name, x, y, f, tilt, yaw in (("ht", -15.5, 102, 119.8, 30, 0), ("lt", 16.3, 102, 119.8, 30, 0), ("sn", -18, 82.8, 93.1, 5.1, 0), ("ft", 27.5, 81.3, 95.9, 13.1, -47.1)):
        put = plane(x, y, f, tilt, yaw)
        c.poly(disc(put, 12.35 + 3.6), 0)
        c.poly(disc(put, 12.35), 1)
        c.poly(disc(put, (12.35 - 4.2) * (1 - hit(t, n, at[name]))), 0)


DDR_ARROW = [(0, -4), (4, 0), (2, 0), (2, 3), (-2, 3), (-2, 0), (-4, 0)]


def ddr(c, t, n):
    for i, j, deg, at in ((1, 0, 0, (0, 3)), (1, 2, 180, (6, 9)), (0, 1, -90, (12, 18)), (2, 1, 90, (15, 21))):
        v = press(t, n, at, (0.3, 1, 0.85, 0.3))
        x, y = 10 * i + 5, 10 * j + 5
        c.poly(octagon(x, y, 5, 2), v)
        c.poly(turn(DDR_ARROW, deg, x, y), 1 - v)
    c.rect(7, 32, 16, 2, 1, 1)


def nostalgia(c, t, n):
    notes = [(key, 3 * beat) for beat, key in enumerate((14, 14, 18, 18, 19, 19, 18))] + [(7, 0), (10, 12), (7, 18)]
    glow = [0] * 28
    for k, at in notes:
        d = (at - t) % n
        for q in (k - 1, k, k + 1):
            glow[q] = max(glow[q], hit(t, n, (at,)))
        if d < 6:
            c.rect(3 * k - 4 if d == 0 else 3 * k - 2, 21 - 4 * d, 11 if d == 0 else 7, 2, 1, 1)
    for i in range(28):
        c.rect(1 + 3 * i, 25, 2, 11, tone(glow[i]), 0.5)
        if i % 7 in (0, 1, 3, 4, 5) and glow[i] < 1:
            c.rect(2 + 3 * i, 25, 2, 5, 1)


def museca(c, t, n):
    corner = [(sin(radians(60 * i)), -cos(radians(60 * i))) for i in range(6)]
    light = [corner[i] for i in (5, 0, 1, 2)]
    for k in range(5):
        x, y = 8.5 + 10 * k, 26.5 if k % 2 else 9.5
        d = (t - 6 * k) % n
        a = (1 if k % 2 else -1) * 360 * (1 - (1 - min(d / 24, 1)) ** 2)
        v = (0.3, 0.7, 1, 1, 1, 1, 0.88, 0.68, 0.32, 0.12)[d] if d < 10 else 0
        c.disc(x, y, 8.5, 1)
        c.disc(x, y, 8.5 - LINE, v)
        c.poly(turn(corner, a, x, y, 4.8), 1 - v)
        c.poly(turn(light, a, x, y, 3.2), v)


def polaris(c, t, n):
    s = sin(2 * pi * t / n)
    length = [22, 20, 19, 18, 17, 17, 17, 17, 18, 19, 20, 22]
    for i, h in enumerate(length):
        c.rect(6 * i, 13, 8, h, 1, 1)
    for i, h in enumerate(length):
        m = i if i < 6 else 11 - i
        rest = (h - 4) * (1 - hit(t, n, (5 - m, 8 + m), (1, 0.5)))
        c.rect(6 * i + 2, 15, 4, round(rest), 0, 0.5)
    for x, q in ((18, s), (56, -s)):
        c.rect(x - 8, 4, 16, 2, REST, 1)
        x += 4.5 * q
        lens = lambda w, h: [(x + w * cos(2 * pi * i / 48), 5 + h * sin(2 * pi * i / 48) * (1 - 0.18 * abs(cos(2 * pi * i / 48)))) for i in range(48)]
        c.poly(lens(4, 6.5), 0)
        c.poly(lens(2, 4.5), 1)


SHOE = smooth([(-11.6, -3.8), (-11.7, -5), (-11.2, -9.2), (-9.8, -11), (-7.6, -9.3), (-4.6, -9), (-1.6, -10.6), (1.4, -8.2), (5, -6), (9.4, -5), (11.8, -4.4), (11.9, -3.8), (4, -3.8), (-4, -3.8)])
SOLE = smooth([(-11.9, -2), (-6, -2), (0, -2), (6, -2), (11.8, -2.1), (12.6, -1.3), (11, 0), (5, 0.1), (-5, 0.1), (-11.2, 0)])


def dancerush(c, t, n):
    def foot(p):
        p %= n
        half = n / 2
        if p < half:
            return 53 - 30 * p / half, 0, 0
        k = (p - half) / half
        return 23 + 30 * k, 10 * sin(pi * k) ** 0.8, 22 * sin(2 * pi * k) * (1 if k < 0.5 else 0.6)

    A, B = foot(t), foot(t + n / 2)
    for i in range(38):
        near = min((abs(2 * i + 1 - f[0]) for f in (A, B) if f[1] < 1), default=99)
        c.rect(2 * i, 34, 2, 2, 1 if near < 10 else REST)
    for (x, y, deg), front in ((B, False), (A, True)):
        base = 32 - y
        shoe, sole = turn(SHOE, deg, x, base), turn(SOLE, deg, x, base)
        for part in (shoe, sole):
            c.outline(part, 4, 0)
            c.poly(part, 0)
        c.poly(shoe, 1)
        c.poly(sole, 1)
        if not front:
            c.poly(turn([(p * 0.8 - 0.3, (q + 6.4) * 0.45 - 6.2) for p, q in SHOE], deg, x, base), 0)


def reflec(c, t, n):
    path = [(12, -6), (33.5, 5), (6.5, 17), (20, 25.5), (33.5, 14), (10, -6)]
    far = [0]
    for (x0, y0), (x1, y1) in zip(path, path[1:]):
        far.append(far[-1] + ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5)

    def at(p, flip):
        i = max(j for j in range(5) if far[j] <= max(0, min(p, 0.9999)) * far[5])
        u = (max(0, p) * far[5] - far[i]) / (far[i + 1] - far[i])
        x, y = (a + (b - a) * u for a, b in zip(path[i], path[i + 1]))
        return (40 - x if flip else x), y

    for x in (0, 38):
        c.rect(x, 0, 2, 36, 1)
    objects = [(((t - 15 * flip) % n) / n, flip) for flip in (0, 1)]
    line = 0
    for p, flip in objects:
        for i in range(1, 5):
            v = max(0, 1 - ((p - far[i] / far[5]) % 1) * n / 4)
            if i == 3:
                line = max(line, v)
            elif v:
                x, y = path[i]
                left = (x < 20) != bool(flip)
                c.rect(0 if left else 38 - 2.4 * v, y - 5, 2 + 2.4 * v, 10, 1, 1)
    c.rect(4, 30, 32, 2, tone(line), 1)
    if line:
        c.rect(6, 30 - 1.4 * line, 28, 2 + 2.8 * line, 1, 1.4)
    for p, flip in objects:
        c.disc(*at(p, flip), 5.6, 0)
        for back, r in ((2.3, 1), (1.5, 1.7)):
            c.disc(*at(p - back / n, flip), r, 1)
        x, y = at(p, flip)
        c.disc(x, y, 4, 1)
        if p > far[3] / far[5]:
            c.disc(x, y, 2, 0)


def ongeki(c, t, n):
    s = sin(2 * pi * t / n)
    c.rect(4, 4, 92, 32, REST, 2)
    c.rect(6, 6, 88, 28, 0, 1)
    for x, beat in ((0, (12,)), (98, (4,))):
        c.rect(x, 0, 2, 16, tone(hit(t, n, beat)), 1)
    for x, beat in ((13, (8, 14)), (23, (9, 13)), (33, (10, 0)), (59, (2, 8)), (69, (1, 5)), (79, (0, 6))):
        c.rect_part(x, 17, 8, 6, hit(t, n, beat), 1.5)
    for x in (18, 78):
        c.rect(x, 9, 4, 3, REST, 1)
    c.rect(42, 13, 16, 2, REST, 1)
    x = 50 + 6 * s
    grip = smooth([(-1.5, -4), (1.5, -4), (2.4, -7.5), (2.3, -10.7), (0, -12), (-2.3, -10.7), (-2.4, -7.5)])
    c.outline(turn(grip, 12 * s, x, 14), 4, 0)
    c.line(x, 14, *turn([(0, -4.5)], 12 * s, x, 14)[0], 2, 1)
    c.poly(turn(grip, 12 * s, x, 14), 1)


def chunithm(c, t, n):
    p = 6 - 6 * cos(2 * pi * t / n)
    rise = {n // 2 + d: d for d in range(-1, 4)} | {d % n: d for d in range(-1, 4)}
    d = rise.get(t)
    level = 0 if d is None else (4, 9, 14, 14, 7)[d + 1]
    for x, sensor in ((0, 2), (86, 84)):
        c.rect(x, 3, 2, 24, 1, 1)
        c.rect(sensor, 8, 2, 14, REST)
        c.rect(sensor, 22 - level, 2, level, 1)
    for i in range(16):
        c.rect(13 + 4 * i, 27, 2, 5, 1 if i + 0.5 > p and i < p + 3.5 else REST)
    c.rect(11, 34, 66, 2, 1, 1)
    if d is not None and d >= 0:
        x = 20 if t < n // 4 or t > 3 * n // 4 else 68
        for q in (0, 1) if d < 3 else (0,):
            yy = 21 - 5 * d + 5 * q
            if yy < 23:
                for w in (-7, 7):
                    c.line(x + w, yy + 2, x, yy - 2.6, 2.2, 1)


def maimai(c, t, n):
    c.disc(18, 18, 13, 1)
    c.disc(18, 18, 11, 0)
    for k in range(8):
        a, to = 22.5 + 45 * k, (3 * k - t) % n
        c.sector(18, 18, 14.7, 18, a - 10, a + 10, tone(hit(t, n, (3 * k,), (1, 0.75, 0.4, 0.15))))
        if to <= 9:
            u = 1 - to / 9
            r, size = 1.2 + 7.6 * u, 0.9 + 2.1 * u
            x, y = 18 + r * sin(radians(a)), 18 - r * cos(radians(a))
            c.disc(x, y, size, 1)
            c.disc(x, y, size - 1.5, 0)


TAIKO_BAR = "d-d-k-d-d-k-D---"


def taiko(c, t, n):
    x0, y, loop = 10.5, 17.5, 150

    def note(x, kind, size=1):
        big, ka = kind == "D", kind == "k"
        r = (10.5 if big else 7.5) * size
        c.disc(x, y, r if big and x == x0 else r + 1.5, 0)
        c.disc(x, y, r, 1)
        if ka:
            c.disc(x, y, r - 1.6, 0)
        if size < 1:
            return
        for side in (-1, 1):
            if big:
                c.poly([(x + side * (4.5 + 2.2 * cos(radians(d))), y - 1.4 + 2.2 * sin(radians(d))) for d in range(-38, 173, 10)], 0)
                c.arc(x + side * 1.6, y + 2.2, 1.6, 1.5, 90, 270, 0)
            else:
                c.disc(x + side * (3 if ka else 3.5), y - 1, 1.2 if ka else 1.35, ka)
                c.arc(x + side * 1.2, y + 1.8, 1.2, 1.1, 90, 270, ka)

    played = [((5 * t - round(loop * i / len(TAIKO_BAR))) % loop / 5, kind) for i, kind in enumerate(TAIKO_BAR) if kind != "-"]
    c.disc(x0, y, 10.5, 1)
    c.disc(x0, y, 8.5 - max([(0, 2, 1.2, 0.5)[int(age)] for age, _ in played if age < 4], default=0), 0)
    for age, kind in played:
        if 1 <= age < 3:
            note(x0, kind, 0.5 if age < 2 else 0.22)
    for age, kind in sorted(played, key=lambda p: p[0] if p[0] >= 1 else loop):
        x = x0 + loop - 5 * age if age >= 1 else x0
        if x < 115:
            note(x, kind)


def ez2(c, t, n):
    c.round_part(16, 18, 16, 0)
    c.round_part(16, 18, 12, 0)
    half_label(c, 16, 18, 5.5, 360 * coast((t - 18) % n, n))
    keys = ((0, 16), (2, 14, 20), (4, 12, 16), (6, 10, 20), (8, 16))
    for i in range(5):
        c.rect(36 + 3 * i, 14 if i % 2 else 22, 4, 6, tone(hit(t, n, keys[i])), 1)


PUMP_ARROW = [(0, 0), (7.5, 0), (5.4, 2.1), (9, 5.7), (9, 7), (7, 9), (5.7, 9), (2.1, 5.4), (0, 7.5)]


def pump(c, t, n):
    beat = ((0,), (3, 21), (9, 15), (12,), (6, 18))
    for q, (x, y, fx, fy) in enumerate(((0, 23, 1, -1), (0, 0, 1, 1), (25, 0, -1, 1), (25, 23, -1, -1))):
        v = press(t, n, beat[q])
        c.rect(x, y, 11, 13, v, 1.5)
        ox, oy = (x + 1 if fx > 0 else x + 10), (y + 2 if fy > 0 else y + 11)
        c.poly([(ox + fx * a, oy + fy * b) for a, b in PUMP_ARROW], 1 - v)
    v = press(t, n, beat[4])
    for half, ink in ((6, 1), (4, v), (2, 1 - v)):
        c.rect(18 - half, 18 - half, 2 * half, 2 * half, ink, half / 4)


def technika(c, t, n):
    c.rect(0, 0, 57, 36, 1, 3)
    c.rect(2, 2, 53, 32, 0, 1.4)
    c.rect(4, 17, 49, 2, REST, 1)
    half = n // 2
    at = lambda s: 7.5 + 3 * (s % half) if s % n < half else 49.5 - 3 * (s % half)
    row = lambda s: 9.5 if s % n < half else 26.5
    c.rect(round(at(t)) - 1, 3 if t < half else 20, 2, 13, 1, 1)
    for step in (1, 5, 9, 13, 18, 22, 27):
        to, gone = (step - t) % n, (t - step) % n
        x, y = at(step), row(step)
        if gone < 4:
            c.disc(x, y, (5.5, 4.5, 3, 1.4)[gone], 1)
        elif to <= 12:
            grow = min(1, (13 - to) / 3)
            c.disc(x, y, 3.5 * grow, 1)
            c.disc(x, y, 1.5 * grow if grow > 0.5 else 0, 0)


def wacca(c, t, n):
    hand, half, R = 3 - 24 * t, 45, 11.4
    on = lambda r, a: (18 + r * sin(radians(a)), 18 - r * cos(radians(a)))
    c.disc(18, 18, 18, REST)
    for i, v in ((2, 0.25), (1, 0.6)):
        c.sector(18, 18, 13, 18, hand + half + 24 * (i - 1), hand + half + 24 * i, tone(v))
    c.disc(18, 18, 13.4, 0)
    for k in range(12):
        c.line(*on(12, 30 * k), *on(19, 30 * k), 1.5, 0)
    c.sector(18, 18, 13.4, 18, hand - half, hand + half, 1)
    way = [i / 96 for i in range(4, 97)]
    edge = lambda side: [on(R * x / (4 - 3 * x), hand - 24 * 14 * (1 - x) + side) for x in way]
    c.poly(edge(-half) + [on(R, hand - half + half * j / 8) for j in range(1, 16)] + edge(half)[::-1], 1)


RUNNERS = {
    "iidx": ("beatmania IIDX", iidx, 84, 24),
    "popn": ("pop'n music", popn, 94, 16),
    "sdvx": ("SOUND VOLTEX", sdvx, 73, 24),
    "jubeat": ("jubeat", jubeat, 36, 30),
    "gf": ("GuitarFreaks", gf, 96, 16),
    "dm": ("DrumMania", dm, 64, 24),
    "ddr": ("DanceDanceRevolution", ddr, 30, 30),
    "nostalgia": ("NOSTALGIA", nostalgia, 85, 24),
    "museca": ("MÚSECA", museca, 57, 30),
    "polaris": ("Polaris Chord", polaris, 74, 16),
    "dancerush": ("DANCERUSH STARDOM", dancerush, 75, 16),
    "reflec": ("REFLEC BEAT", reflec, 40, 30),
    "ongeki": ("O.N.G.E.K.I.", ongeki, 100, 16),
    "chunithm": ("CHUNITHM", chunithm, 88, 16),
    "maimai": ("maimai DX", maimai, 36, 24),
    "taiko": ("Taiko no Tatsujin", taiko, 100, 30),
    "ez2": ("EZ2DJ / EZ2AC", ez2, 52, 24),
    "pump": ("PUMP IT UP", pump, 36, 24),
    "technika": ("DJMAX TECHNIKA", technika, 57, 30),
    "wacca": ("WACCA", wacca, 36, 15),
}


def frame(id, t, scale=1):
    _, draw, width, count = RUNNERS[id]
    canvas = Canvas(width, scale)
    draw(canvas, t, count)
    return canvas.done()
