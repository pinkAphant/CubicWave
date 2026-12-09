"""Brass desk tray with three wax-sealed love letters and a rose."""
import sand3d as s3d

BRASS = ("brass", "#d4a843")
PAPER = ("fabric", "#faf7f2")
WAX = ("plastic", "#b82525")
LEAF = ("leaf", "#287a3d")


def build():
    parts = []
    tray = s3d.at(s3d.material(s3d.box("beveled_brass_letter_tray", 240, 180, 18), *BRASS), z=0)
    parts.append(s3d.chamfer(tray, 4))
    for i, (x, y, z, rz) in enumerate(((-35, -12, 18, -8), (-28, 8, 27, 5), (-20, 28, 36, -4))):
        parts.append(s3d.at(s3d.material(s3d.box(f"love_letter_envelope_{i}", 145, 92, 10), *PAPER), x=x, y=y, z=z, rz=rz))
        parts.append(s3d.at(s3d.material(s3d.box(f"heart_wax_seal_{i}", 20, 20, 10), *WAX), x=x + 25, y=y - 12, z=z + 10, rz=45))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("rose_stem", 10, 105), *LEAF), x=78, y=20, z=18))
        parts.append(s3d.at(s3d.material(s3d.sphere("rose_bud", 42), *WAX), x=78, y=20, z=113))
    return s3d.assembly("val_love_letter_wax_seal_tray", *parts)
