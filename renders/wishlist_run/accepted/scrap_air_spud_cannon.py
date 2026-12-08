"""Wheeled compressed-air scrap cannon with propane tank and dump valve."""
import sand3d as s3d

PINE = ("pine", "#8A6D4A")
RUBBER = ("rubber", "#222426")
BLUE = ("painted_metal", "#2E5A88")
BRASS = ("brass", "#C49A42")
STEEL = ("steel", "#52565C")


def build():
    parts = []
    # Lawnmower wheels at z=0 (d=220, centers at z=110)
    with s3d.facets(12):
        for side, wx in [("left", -290), ("right", 290)]:
            wheel = s3d.at(
                s3d.material(s3d.cylinder(f"mower_wheel_{side}", 220, 60), *RUBBER),
                x=wx,
                y=220,
                z=110,
                ry=90,
            )
            parts.append(wheel)

    # Pine gun-carriage frame (z=110..220)
    carriage = s3d.at(s3d.material(s3d.box("pine_carriage", 520, 680, 110), *PINE), y=40, z=110)
    parts.append(carriage)

    # Painted_metal propane pressure tank (d=240, h=560, z=220..780)
    with s3d.facets(12):
        tank = s3d.at(
            s3d.material(s3d.cylinder("propane_pressure_tank", 240, 560), *BLUE),
            y=180,
            z=220,
        )
        parts.append(tank)

    # Brass dump valve on tank
    valve = s3d.at(s3d.material(s3d.box("brass_dump_valve", 60, 60, 60), *BRASS), y=40, z=680)
    parts.append(valve)

    # 100 mm steel barrel (y=-300..+720 = 1020 mm, z=320..420)
    with s3d.facets(16):
        barrel = s3d.at(
            s3d.material(s3d.cylinder("steel_barrel", 100, 1020), *STEEL),
            y=720,
            z=370,
            rx=90,
        )
        parts.append(barrel)

    return s3d.assembly("scrap_air_spud_cannon", *parts)
