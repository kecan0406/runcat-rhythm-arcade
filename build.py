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


def write_preview(id, count):
    images = []
    for t in range(count):
        alpha = frame(id, t, 3).getchannel("A")
        image = Image.new("L", (alpha.width + 2 * PADDING, alpha.height + 2 * PADDING), MENU_BAR)
        image.paste(255, (PADDING, PADDING), alpha)
        images.append(image)
    images[0].save(PREVIEWS / f"{id}.gif", save_all=True, append_images=images[1:], duration=70, loop=0)


def build(id):
    title, _, width, count = RUNNERS[id]
    assert 10 <= width <= 100 and 2 <= count <= 30, id
    images = [frame(id, t) for t in range(count)]
    assert all(image.size == (width, 36) for image in images), id
    frames = [png(image) for image in images]
    still = sum(frames[i] == frames[i - 1] for i in range(count))
    assert still <= count / 4, f"{id} stands still for {still} of {count} frames"
    write_zip(id, title, frames)
    write_preview(id, count)


if __name__ == "__main__":
    for folder in (ZIPS, PREVIEWS):
        shutil.rmtree(folder, ignore_errors=True)
        folder.mkdir()
    with ProcessPoolExecutor() as pool:
        list(pool.map(build, RUNNERS))
    print(f"Built {len(RUNNERS)} runners")
