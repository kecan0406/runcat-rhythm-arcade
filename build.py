# /// script
# requires-python = ">=3.11"
# dependencies = ["pillow==11.3.0"]
# ///
import io
import json
import shutil
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from PIL import Image

from runners import RUNNERS, frame

ROOT = Path(__file__).parent
ZIPS = ROOT / "zips"
PREVIEWS = ROOT / "previews"
MENU_BAR = 38
PADDING = 18
BANNER = ("iidx", "sdvx", "pump", "nostalgia", "maimai", "dm", "ez2")


def png(image):
    buffer = io.BytesIO()
    image.save(buffer, "PNG", optimize=True)
    return buffer.getvalue()


def write_zip(id, title, frames):
    metadata = {"author": "me", "displayName": {"en": title}, "type": "monochrome", "tags": []}
    files = {"metadata.json": json.dumps(metadata, ensure_ascii=False, indent=2).encode()}
    files |= {f"frames/{id}-frame-{i}.png": data for i, data in enumerate(frames)}
    with ZipFile(ZIPS / f"{id}.zip", "w", ZIP_DEFLATED) as archive:
        for name, data in files.items():
            # A fixed date keeps rebuilt archives byte-identical
            info = ZipInfo(name)
            info.external_attr = 0o644 << 16
            archive.writestr(info, data, ZIP_DEFLATED)


def write_gif(name, ids, count, gap=0):
    images = []
    for t in range(count):
        alphas = [frame(id, t, 3).getchannel("A") for id in ids]
        width = sum(alpha.width for alpha in alphas) + gap * (len(ids) - 1)
        image = Image.new("L", (width + 2 * PADDING, alphas[0].height + 2 * PADDING), MENU_BAR)
        x = PADDING
        for alpha in alphas:
            image.paste(255, (x, PADDING), alpha)
            x += alpha.width + gap
        images.append(image)
    images[0].save(PREVIEWS / f"{name}.gif", save_all=True, append_images=images[1:], duration=70, loop=0)


def write_banner():
    counts = {RUNNERS[id][3] for id in BANNER}
    assert len(counts) == 1, "banner runners must share a frame count to loop together"
    write_gif("banner", BANNER, counts.pop(), 54)


def build(id):
    title, _, width, count = RUNNERS[id]
    assert 10 <= width <= 100 and 2 <= count <= 30, id
    images = [frame(id, t) for t in range(count)]
    assert all(image.size == (width, 36) for image in images), id
    frames = [png(image) for image in images]
    still = sum(frames[i] == frames[i - 1] for i in range(count))
    assert still <= count / 4, f"{id} stands still for {still} of {count} frames"
    write_zip(id, title, frames)
    write_gif(id, [id], count)


if __name__ == "__main__":
    for folder in (ZIPS, PREVIEWS):
        shutil.rmtree(folder, ignore_errors=True)
        folder.mkdir()
    with ProcessPoolExecutor() as pool:
        banner = pool.submit(write_banner)
        list(pool.map(build, RUNNERS))
        banner.result()
    print(f"Built {len(RUNNERS)} runners")
