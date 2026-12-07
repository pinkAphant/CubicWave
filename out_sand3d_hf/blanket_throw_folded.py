"""blanket_throw_folded — 520x380x110 mm neatly folded knit throw blanket stack,
three soft-chamfered slabs with stepped open edges at -Y, U-fold spine at +Y,
and tasseled fringe nubs along the open edge."""
import sand3d as s3d

W, D, H = 520, 380, 110
FABRIC = ("fabric", "#B86B43")

SLAB_H = 34


def build():
    parts = []
    # rounded U-fold spine along +Y connecting all three slabs
    parts.append(s3d.material(s3d.at(
        s3d.box("ufold_spine", 460, 30, 100), y=170, z=4), *FABRIC))
    # three stacked folded slabs with 4 mm stepped gaps
    dims = [(W, D), (W - 14, D - 12), (W - 28, D - 24)]
    for i, (w, d) in enumerate(dims):
        slab = s3d.at(s3d.box(f"folded_slab_{i}", w, d, SLAB_H), y=i * 6, z=i * (SLAB_H + 4))
        parts.append(s3d.material(slab, *FABRIC))
    # chunky tasseled fringe nubs along the -Y open edge of the stack
    for j in range(7):
        x = -225 + j * 75
        parts.append(s3d.material(s3d.at(
            s3d.box(f"fringe_nub_{j}", 34, 24, 22), x=x, y=-178, z=42), *FABRIC))
    return s3d.assembly("blanket_throw_folded", *parts)
