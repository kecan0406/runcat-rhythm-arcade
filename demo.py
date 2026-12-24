from math import cos, pi

from PIL import Image, ImageDraw, ImageFont

from runners import RUNNERS, frame

BAR = 38
PADDING = 18
BANNER = ("iidx", "sdvx", "pump", "nostalgia", "maimai", "dm", "ez2")
THEMES = (("iidx", 0, 246, 226), ("pump", 255, 44, 24))


def save_gif(path, images, duration):
    images[0].save(path, save_all=True, append_images=images[1:], duration=duration, loop=0)


def write_gif(path, ids, count, gap=0):
    images = []
    for t in range(count):
        alphas = [frame(id, t, 3).getchannel("A") for id in ids]
        width = sum(alpha.width for alpha in alphas) + gap * (len(ids) - 1)
        image = Image.new("L", (width + 2 * PADDING, alphas[0].height + 2 * PADDING), BAR)
        x = PADDING
        for alpha in alphas:
            image.paste(255, (x, PADDING), alpha)
            x += alpha.width + gap
        images.append(image)
    save_gif(path, images, 70)


def write_banner(path):
    counts = {RUNNERS[id][3] for id in BANNER}
    assert len(counts) == 1, "banner runners must share a frame count to loop together"
    write_gif(path, BANNER, counts.pop(), 54)


def draw_panel(alpha, ink, bar, desk, cpu):
    image = Image.new("L", (720, 200), desk)
    d = ImageDraw.Draw(image)
    font, big = ImageFont.load_default(25), ImageFont.load_default(34)
    d.rectangle((0, 0, 720, 47), fill=bar)
    d.text((24, 24), "Finder", ink, font, "lm")
    d.text((124, 24), "File", ink, font, "lm")
    d.text((184, 24), "Edit", ink, font, "lm")
    d.text((688, 24), "9:41", ink, font, "rm")
    d.rounded_rectangle((566, 14, 606, 34), 6, outline=ink, width=2)
    d.rounded_rectangle((570, 18, 594, 30), 3, fill=ink)
    d.rounded_rectangle((609, 20, 612, 28), 1, fill=ink)
    image.paste(ink, (540 - alpha.width, 6), alpha)
    d.text((40, 122), "CPU", ink, big, "lm")
    d.text((672, 122), f"{cpu:.0f}%", ink, big, "rm")
    track = (bar + ink) // 2
    d.rounded_rectangle((140, 114, 560, 130), 8, outline=track, width=2)
    d.rounded_rectangle((140, 114, 140 + 420 * cpu / 100, 130), 8, fill=ink)
    return image


def write_menu_bar(path):
    # The app plays 2 fps for every 5% of CPU
    steps, seconds = 160, 0.05
    loads = [45 - 35 * cos(2 * pi * i / steps) for i in range(steps)]
    fps = [2 * load / 5 for load in loads]
    # Round the total to whole loops so the GIF repeats without a jump
    total = sum(fps) * seconds
    scale = 24 * round(total / 24) / total
    images, position = [], 0
    for load, rate in zip(loads, fps):
        image = Image.new("L", (1440, 200))
        for i, (id, *colors) in enumerate(THEMES):
            alpha = frame(id, int(position + 1e-6) % RUNNERS[id][3]).getchannel("A")
            image.paste(draw_panel(alpha, *colors, load), (720 * i, 0))
        images.append(image)
        position += rate * seconds * scale
    save_gif(path, images, round(seconds * 1000))


def write_social(path):
    image = Image.new("L", (1280, 640), BAR)
    d = ImageDraw.Draw(image)
    d.text((640, 92), "RunCat Rhythm Arcade", 255, ImageFont.load_default(68), "mm", stroke_width=1, stroke_fill=255)
    d.text((640, 156), "Twenty rhythm game controllers for your macOS menu bar", 170, ImageFont.load_default(28), "mm")
    for i, id in enumerate(RUNNERS):
        alpha = frame(id, RUNNERS[id][3] // 3, 2).getchannel("A")
        x, y = 144 + 248 * (i % 5), 262 + 100 * (i // 5)
        image.paste(255, (x - alpha.width // 2, y - 36), alpha)
    image.save(path, optimize=True)
