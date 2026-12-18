"""Stripped car ladder chassis on blocks, 1740x4280x920 mm, floor z=0."""
import sand3d as s3d

STEEL = ("steel", "#5c4234")
CONC = ("concrete", "#787a74")
DARK = ("steel", "#2e3034")


def build():
    parts = []
    # four concrete blocks at z=0..160
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"block_{sx}_{sy}", 220, 220, 160), *CONC),
                                x=sx * 700, y=sy * 1500, z=0))
    # ladder frame rails
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_{sx}", 60, 4280, 80), *STEEL),
                            x=sx * 420, z=160))
    # crossmembers
    for i, y in enumerate((-1900, -950, 0, 950, 1900)):
        parts.append(s3d.at(s3d.material(s3d.box(f"cross_{i}", 840, 60, 60), *STEEL), y=y, z=180))
    # front and rear axle housings resting on the blocks
    for tag, y in (("front", -1500), ("rear", 1500)):
        parts.append(s3d.at(s3d.material(s3d.box(f"axle_{tag}", 1740, 90, 90), *DARK), y=y, z=160))
        parts.append(s3d.at(s3d.material(s3d.box(f"diff_{tag}", 260, 260, 200), *DARK), y=y, z=140))
    # steering column rising from the front crossmember
    parts.append(s3d.at(s3d.material(s3d.box("steering_column", 50, 50, 680), *DARK), y=-1400, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("steering_wheel", 320, 40, 40), *DARK), y=-1400, z=920))
    return s3d.assembly("junkyard_stripped_car_chassis", *parts)
