"""Render wishlist_run accepted programs to PNG + a contact sheet, reusing sand3d/render_previews.render().
Run: .venv-sand3d\\Scripts\\python.exe tools/render_wishlist_sheet.py [N]
Output: renders/wishlist_run/previews/<id>.png and contact_sheet.png
"""
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "sand3d"))
import bpy  # noqa: E402,F401  (must load before mathutils)
import mathutils  # noqa: E402
import sand3d as s3d  # noqa: E402
import render_previews as rp  # noqa: E402

ACC = ROOT / "renders" / "wishlist_run" / "accepted"
OUTD = ROOT / "renders" / "wishlist_run" / "previews"
STAGE = ROOT / "renders" / "wishlist_run" / "_stage"
(STAGE / "sand3d" / "programs").mkdir(parents=True, exist_ok=True)
OUTD.mkdir(parents=True, exist_ok=True)
rp.globals_ = None
rp.mathutils = mathutils
rp.ROOT = STAGE
rp.OUT = OUTD

n = int(sys.argv[1]) if len(sys.argv) > 1 else 24
files = sorted(ACC.glob("*.py"))[:n]
done = []
for f in files:
    shutil.copy(f, STAGE / "sand3d" / "programs" / f.name)
    try:
        s3d.empty_scene()
        rp.render(f.stem, f"{f.stem}.png")
        done.append(f.stem)
    except Exception as e:
        print("FAIL", f.stem, e)

# contact sheet via bpy image API-free path: use PIL if available
try:
    from PIL import Image, ImageDraw
    cols, cell = 6, 300
    rows = (len(done) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * cell, rows * (cell + 20)), (20, 20, 24))
    d = ImageDraw.Draw(sheet)
    for i, mid in enumerate(done):
        im = Image.open(OUTD / f"{mid}.png").convert("RGB").resize((cell, cell))
        x, y = (i % cols) * cell, (i // cols) * (cell + 20)
        sheet.paste(im, (x, y))
        d.text((x + 4, y + cell + 3), mid[:44], fill=(220, 220, 220))
    sheet.save(OUTD / "contact_sheet.png")
    print("sheet", OUTD / "contact_sheet.png")
except ImportError:
    print("no PIL; individual PNGs only")
