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

from demo import write_banner, write_gif, write_menu_bar, write_social
from runners import RUNNERS, frame

ROOT = Path(__file__).parent
ZIPS = ROOT / "zips"
PREVIEWS = ROOT / "previews"
SHEETS = ROOT / "sheets"
SCALES = (1, 3, 8)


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


def write_sheets(id, width, count):
    for scale in SCALES:
        sheet = Image.new("RGBA", (width * scale, 36 * scale * count))
        for t in range(count):
            sheet.paste(frame(id, t, scale), (0, 36 * scale * t))
        sheet.save(SHEETS / f"{scale}x" / f"{id}.png", optimize=True)


def write_index():
    keys = ("id", "title", "width", "count")
    rows = [dict(zip(keys, (id, title, width, count))) for id, (title, _, width, count) in RUNNERS.items()]
    lines = ",\n".join("  " + json.dumps(row, ensure_ascii=False) for row in rows)
    (SHEETS / "runners.js").write_text(f"const RUNNERS = [\n{lines},\n];\n")


def build(id):
    title, _, width, count = RUNNERS[id]
    assert 10 <= width <= 100 and 2 <= count <= 30, id
    images = [frame(id, t) for t in range(count)]
    assert all(image.size == (width, 36) for image in images), id
    frames = [png(image) for image in images]
    still = sum(frames[i] == frames[i - 1] for i in range(count))
    assert still <= count / 4, f"{id} stands still for {still} of {count} frames"
    write_zip(id, title, frames)
    write_gif(PREVIEWS / f"{id}.gif", [id], count)
    write_sheets(id, width, count)


if __name__ == "__main__":
    for folder in (ZIPS, PREVIEWS, SHEETS):
        shutil.rmtree(folder, ignore_errors=True)
        folder.mkdir()
    for scale in SCALES:
        (SHEETS / f"{scale}x").mkdir()
    write_index()
    with ProcessPoolExecutor() as pool:
        extras = [
            pool.submit(write_banner, PREVIEWS / "banner.gif"),
            pool.submit(write_menu_bar, PREVIEWS / "menu-bar.gif"),
            pool.submit(write_social, PREVIEWS / "social.png"),
        ]
        list(pool.map(build, RUNNERS))
        for extra in extras:
            extra.result()
    print(f"Built {len(RUNNERS)} runners")
