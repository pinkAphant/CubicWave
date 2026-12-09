"""Smelted Metal Ingot Stack Pallet 780x620x480 mm seated at z=0: pine skid stacked with trapezoidal steel, copper, and brass ore bars."""
import sand3d as s3d

PINE = ("pine", "#9A7044")
STEEL = ("steel", "#8C96A0")
COPPER = ("copper", "#C8723A")
BRASS = ("brass", "#E2B44C")


def _bar(name, mat, w, d, h, x, y, z):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat), x=x, y=y, z=z)


def build():
    parts = []
    for i, sx in enumerate((-320, 0, 320)):
        parts.append(_bar(f"skid_runner_{i}", PINE, 90, 620, 60, x=sx, y=0, z=0))
    for i, sy in enumerate((-240, 0, 240)):
        parts.append(_bar(f"skid_plank_{i}", PINE, 780, 120, 30, x=0, y=sy, z=60))

    # trapezoidal ore bars: 3 wide x 2 deep x 2 tall courses
    for c in range(2):
        zc = 90 + c * 195
        for r, (mat, w, d) in enumerate(((STEEL, 220, 110), (COPPER, 200, 100), (BRASS, 180, 90))):
            for i, sx in enumerate((-250, 0, 250)):
                parts.append(_bar(f"bar_c{c}_r{r}_{i}", mat, w, d, 195, x=sx, y=0, z=zc))

    return s3d.assembly("smithy_ingot_stack_pallet", *parts)
