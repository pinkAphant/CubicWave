"""Hanging tavern mug sign with wrought-iron bracket and carved oak plaque."""
import sand3d as s3d

STEEL = ("steel", "#262A30")
OAK = ("oak", "#7A5230")
BRASS = ("brass", "#D8A84E")
FOAM = ("snow", "#F4EFE0")


def build():
    parts = []
    # Wrought-iron wall bracket seated at z=0
    wall_plate = s3d.at(s3d.material(s3d.box("bracket_wall_plate", 40, 140, 920), *STEEL), x=-410, y=0, z=0)
    arm_top = s3d.at(s3d.material(s3d.box("bracket_arm_top", 860, 36, 36), *STEEL), x=0, y=0, z=884)
    parts.extend([wall_plate, arm_top])

    # Scrolled wrought-iron support braces
    for sx in (-280, 280):
        brace = s3d.at(s3d.material(s3d.box(f"brace_{sx}", 24, 24, 220), *STEEL), x=sx, y=0, z=680, ry=35)
        parts.append(brace)

    # Suspended oak plaque (860 x 36 x 520 at z=180..700)
    plaque = s3d.at(s3d.material(s3d.box("oak_sign_plaque", 860, 36, 520), *OAK), x=0, y=0, z=180)
    parts.append(plaque)

    # Raised foaming ale mug relief on front (-Y)
    with s3d.facets(10):
        mug_body = s3d.at(s3d.material(s3d.cylinder("ale_mug_relief", 220, 60), *BRASS), x=-40, y=-18, z=320, rx=90)
        mug_foam = s3d.at(s3d.material(s3d.sphere("ale_foam_relief", 180), *FOAM), x=-40, y=-48, z=480)
        mug_handle = s3d.at(s3d.material(s3d.torus("ale_mug_handle", 140, 28), *BRASS), x=110, y=-48, z=430, rx=90)
        parts.extend([mug_body, mug_foam, mug_handle])

    return s3d.assembly("tavern_hanging_mug_sign", *parts)
