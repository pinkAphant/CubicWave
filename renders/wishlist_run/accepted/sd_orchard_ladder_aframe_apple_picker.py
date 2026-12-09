"""Wooden A-frame orchard picking ladder with six rungs and hanging apple bucket."""
import sand3d as s3d

OAK = ("oak", "#7D5432")
STEEL = ("steel", "#383E45")
APPLE = ("plastic", "#C82E26")

WIDTH = 620
DEPTH = 960
HEIGHT = 1780


def build():
    parts = []
    # Front & rear oak side rails (620 mm wide, 960 mm deep, 1780 mm tall)
    for side, sx in [("left", -280), ("right", 280)]:
        front_rail = s3d.at(
            s3d.material(s3d.box(f"front_rail_{side}", 44, 44, 1780), *OAK),
            x=sx,
            y=-458,
            z=0,
        )
        rear_rail = s3d.at(
            s3d.material(s3d.box(f"rear_rail_{side}", 44, 44, 1780), *OAK),
            x=sx,
            y=458,
            z=0,
        )
        parts.extend([front_rail, rear_rail])

    # Six flat oak rungs spanning between front and rear rails
    for i in range(6):
        rz = 220 + i * 260
        rung = s3d.at(
            s3d.material(s3d.box(f"ladder_rung_{i}", WIDTH - 88, 44, 36), *OAK),
            x=0,
            y=-20 + i * 8,
            z=rz,
        )
        parts.append(rung)

    # Rear support struts connecting front and rear rails
    for side, sx in [("left", -280), ("right", 280)]:
        strut = s3d.at(
            s3d.material(s3d.box(f"rear_strut_{side}", 36, 920, 36), *OAK),
            x=sx,
            y=0,
            z=880,
            rx=22,
        )
        parts.append(strut)

    # Hanging galvanized steel bucket of red apples on right rail
    with s3d.facets(8):
        bucket = s3d.at(
            s3d.material(s3d.cylinder("steel_bucket", 180, 190), *STEEL),
            x=280,
            y=-120,
            z=620,
        )
        apple_1 = s3d.at(
            s3d.material(s3d.sphere("apple_1", 90), *APPLE),
            x=260,
            y=-140,
            z=780,
        )
        apple_2 = s3d.at(
            s3d.material(s3d.sphere("apple_2", 90), *APPLE),
            x=300,
            y=-100,
            z=780,
        )
        parts.extend([bucket, apple_1, apple_2])

    return s3d.assembly("sd_orchard_ladder_aframe_apple_picker", *parts)
