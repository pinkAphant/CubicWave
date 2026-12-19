"""Retro pink 5-heart waffle maker propped open at z=0."""
import sand3d as s3d

PINK = ("painted_metal", "#f472b6")
STEEL = ("steel", "#27272a")
OAK = ("oak", "#d9a05b")


def build():
    parts = []
    # Lower clamshell base (210 x 240 x 32 at z=0)
    base = s3d.at(s3d.material(s3d.box("waffle_base", 210, 240, 32), *PINK), z=0)
    parts.append(base)

    # Steel 5-heart grid plate seated on base
    grid_plate = s3d.at(s3d.material(s3d.box("steel_grid_plate", 186, 216, 10), *STEEL), z=32)
    parts.append(grid_plate)

    # Golden oak waffle resting on grid plate
    with s3d.facets(8):
        waffle = s3d.at(s3d.material(s3d.cylinder("golden_oak_waffle", 170, 14), *OAK), z=42)
        parts.append(waffle)

    # Upper clamshell lid propped open at 95 deg via lid_hinge
    lid = s3d.at(s3d.material(s3d.box("waffle_lid", 206, 236, 24), *PINK), z=32)
    lid_grp = s3d.group("waffle_lid_group", lid)
    lid_grp = s3d.at(lid_grp, y=110, z=32, rx=-95)
    s3d.joint("lid_hinge", lid_grp, on=s3d.bbox(base, "+Y+Z"), kind="revolute", axis="X", range=(0, 95))
    parts.append(lid_grp)

    return s3d.assembly("val_heart_waffle_maker_pink", *parts)
