"""Boxy Eastern-bloc roadtrip sedan with hinged trunk lid."""
import sand3d as s3d

BODY = ("painted_metal", "#B89E68")
TRIM = ("painted_metal", "#242628")
CHROME = ("chrome", "#CFD6DC")
GLASS = ("glass", "#283C48")
RUBBER = ("rubber", "#1E2024")
HEADLAMP = ("light", "#FFF0C0")
AMBER = ("light", "#E88B24")

WHEEL_D = 620
WHEEL_R = WHEEL_D // 2
AXLE_Y_FRONT = 1320
AXLE_Y_REAR = -1280
TRACK_X = 720


def build():
    parts = []
    # Boxy sedan lower body (y=-2060..2060)
    lower = s3d.at(s3d.material(s3d.box("sedan_lower_body", 1640, 4120, 480), *BODY), z=220)
    s3d.chamfer(lower, 30, edges="all")
    parts.append(lower)

    # Boxy greenhouse cabin (y=-1180..+480)
    cabin = s3d.at(s3d.material(s3d.box("sedan_cabin", 1480, 1660, 520), *BODY), y=-350, z=700)
    s3d.chamfer(cabin, 24, edges="top")
    parts.append(cabin)

    # Side & rear windows
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"side_glass_{sx}", 24, 1380, 320), *GLASS), x=sx * 742, y=-350, z=780))
    parts.append(s3d.at(s3d.material(s3d.box("rear_glass", 1240, 24, 320), *GLASS), y=-1184, z=780))
    parts.append(s3d.at(s3d.material(s3d.box("front_glass", 1260, 24, 320), *GLASS), y=484, z=780))

    # Chrome roof gutter trim rails
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"gutter_trim_{sx}", 24, 1680, 24), *CHROME), x=sx * 746, y=-350, z=1200))

    # Front grille, round headlamps, bumpers
    parts.append(s3d.at(s3d.material(s3d.box("front_grille", 680, 32, 220), *TRIM), y=2068, z=420))
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"headlamp_{sx}", 180, 36, 160), *HEADLAMP), x=sx * 540, y=2066, z=440))
        parts.append(s3d.at(s3d.material(s3d.box(f"taillamp_{sx}", 160, 36, 200), *AMBER), x=sx * 620, y=-2066, z=440))
        parts.append(s3d.at(s3d.material(s3d.box(f"front_bumper_{sx}", 180, 80, 140), *TRIM), x=sx * 640, y=2040, z=240))
        parts.append(s3d.at(s3d.material(s3d.box(f"rear_bumper_{sx}", 180, 80, 140), *TRIM), x=sx * 640, y=-2040, z=240))

    # Hinged trunk lid on revolute joint
    trunk_lid = s3d.at(s3d.material(s3d.box("trunk_lid", 1420, 840, 48), *BODY), y=-1620, z=700)
    s3d.chamfer(trunk_lid, 12, edges="top")
    s3d.joint("trunk_hinge", trunk_lid, on=s3d.bbox(cabin, "-Y+Z"), kind="revolute", axis="X", range=(0, 75))
    parts.append(trunk_lid)

    # 4 rubber tires seated at z=0
    with s3d.facets(14):
        for i, (wx, wy) in enumerate(((-TRACK_X, AXLE_Y_FRONT), (TRACK_X, AXLE_Y_FRONT), (-TRACK_X, AXLE_Y_REAR), (TRACK_X, AXLE_Y_REAR))):
            tire = s3d.material(s3d.cylinder(f"tire_{i}", WHEEL_D, 220), *RUBBER)
            parts.append(s3d.at(tire, x=wx - 110, y=wy, z=WHEEL_R, ry=90))
            hub = s3d.material(s3d.cylinder(f"hub_{i}", 320, 240), *CHROME)
            parts.append(s3d.at(hub, x=wx - 120, y=wy, z=WHEEL_R, ry=90))

    return s3d.assembly("roadtrip_eastern_lada_sedan", *parts)
