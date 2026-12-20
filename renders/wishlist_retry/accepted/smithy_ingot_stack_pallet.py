"""Smelted Metal Ingot Stack Pallet 780x620x480 mm seated at z=0: pine skid stacked with trapezoidal steel, copper, and brass ore bars."""
import sand3d as s3d

PINE = ("pine", "#9A7044")
STEEL = ("steel", "#8C96A0")
COPPER = ("copper", "#C8723A")
BRASS = ("brass", "#E2B44C")


def build():
    parts = []
    for sy in (-220, 220):
        parts.append(s3d.at(s3d.material(s3d.box(f"skid_{sy}", 780, 90, 60), *PINE), y=sy, z=0))
    for sx in (-240, 0, 240):
        parts.append(s3d.at(s3d.material(s3d.box(f"plank_{sx}", 220, 620, 30), *PINE), x=sx, z=60))

    # 3 layers x 3 bars of trapezoidal ore ingots (180 x 120 x 120)
    for row in range(3):
        for col in range(3):
            mat = (STEEL, COPPER, BRASS)[row]
            ingot = s3d.wedge(f"ingot_{row}_{col}", 180, 120, 120, top=110)
            parts.append(s3d.at(s3d.material(ingot, *mat), x=-200 + col * 200, y=-140 + row * 140, z=90))
    return s3d.assembly("smithy_ingot_stack_pallet", *parts)
