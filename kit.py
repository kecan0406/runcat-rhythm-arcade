from math import atan2, cos, pi, radians, sin

from PIL import Image, ImageChops, ImageDraw

H = 36
REST = 0.5
LINE = 2


class Canvas:
    def __init__(self, w, scale=1):
        self.w, self.scale = w, scale
        self.S = scale * (8 if scale == 1 else 3)
        self.im = Image.new("L", (w * self.S, H * self.S), 0)
        self.d = ImageDraw.Draw(self.im)

    def poly(self, pts, a):
        # Pillow fills both end samples of a run, so keep only the overlap of two offset masks
        masks = []
        for off in (0, -1):
            m = Image.new("L", self.im.size, 0)
            ImageDraw.Draw(m).polygon([(x * self.S + off, y * self.S + off) for x, y in pts], fill=255)
            masks.append(m)
        self.im.paste(round(255 * a), mask=ImageChops.darker(*masks))

    def rect(self, x, y, w, h, a, r=0):
        S = self.S
        if w > 0 and h > 0:
            self.d.rounded_rectangle((x * S, y * S, (x + w) * S - 1, (y + h) * S - 1), r * S, fill=round(255 * a))

    def disc(self, cx, cy, r, a):
        S = self.S
        if 2 * r * S >= 1:
            self.d.ellipse(((cx - r) * S, (cy - r) * S, (cx + r) * S - 1, (cy + r) * S - 1), fill=round(255 * a))

    def sector(self, cx, cy, r0, r1, a0, a1, a):
        k = max(4, int(abs(a1 - a0) / 2))
        at = lambda r, d: (cx + r * sin(radians(d)), cy - r * cos(radians(d)))
        angs = [a0 + (a1 - a0) * i / k for i in range(k + 1)]
        self.poly([at(r1, d) for d in angs] + [at(r0, d) for d in reversed(angs)], a)

    def arc(self, cx, cy, r, w, a0, a1, a):
        self.sector(cx, cy, r - w / 2, r + w / 2, a0, a1, a)
        for d in (a0, a1):
            self.disc(cx + r * sin(radians(d)), cy - r * cos(radians(d)), w / 2, a)

    def line(self, x0, y0, x1, y1, w, a):
        d = atan2(y1 - y0, x1 - x0)
        px, py = -sin(d) * w / 2, cos(d) * w / 2
        self.poly([(x0 + px, y0 + py), (x1 + px, y1 + py), (x1 - px, y1 - py), (x0 - px, y0 - py)], a)
        self.disc(x0, y0, w / 2, a)
        self.disc(x1, y1, w / 2, a)

    def outline(self, pts, w, a):
        for p, q in zip(pts, pts[1:] + pts[:1]):
            self.line(*p, *q, w, a)

    def round_part(self, cx, cy, r, v):
        self.disc(cx, cy, r, 1)
        self.disc(cx, cy, (r - LINE) * (1 - v), 0)

    def rect_part(self, x, y, w, h, v, r=1.6):
        i = LINE + round(v * (min(w, h) / 2 - LINE))
        self.rect(x, y, w, h, 1, r)
        self.rect(x + i, y + i, w - 2 * i, h - 2 * i, 0, max(0, r - i * 0.7))

    def done(self):
        a = self.im.resize((self.w * self.scale, H * self.scale), Image.Resampling.BOX)
        black = Image.new("L", a.size, 0)
        return Image.merge("RGBA", (black, black, black, a))


def tone(v, rest=REST):
    return rest + (1 - rest) * v


def hit(t, n, at, tail=(1, 0.6, 0.25)):
    return max((tail[(t - h) % n] for h in at if (t - h) % n < len(tail)), default=0)


# The steps skip 0.5, where a part swapping black for white would vanish
def press(t, n, at, steps=(0.32, 1, 1, 0.7, 0.3)):
    return max((dict(enumerate(steps, -1)).get((t - h + 1) % n - 1, 0) for h in at), default=0)


def coast(d, n):
    return 1 - (1 - min(d / n, 1)) ** 2


def turn(pts, deg, cx=0, cy=0, k=1):
    c, s = cos(radians(deg)), sin(radians(deg))
    return [(cx + k * (x * c - y * s), cy + k * (x * s + y * c)) for x, y in pts]


def smooth(pts, n=8):
    out = []
    m = len(pts)
    for i in range(m):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % m], pts[(i + 2) % m]
        for j in range(n):
            t = j / n
            out.append(tuple(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t**3) for a, b, c, d in zip(p0, p1, p2, p3)))
    return out


def octagon(cx, cy, half, cut):
    return [(cx - half + cut, cy - half), (cx + half - cut, cy - half), (cx + half, cy - half + cut), (cx + half, cy + half - cut), (cx + half - cut, cy + half), (cx - half + cut, cy + half), (cx - half, cy + half - cut), (cx - half, cy - half + cut)]
