"""Boxy Eastern-bloc roadtrip sedan with hinged trunk lid."""
import sand3d as s3d

BODY = ("painted_metal", "#B89E68")
TRIM = ("chrome", "#CFD6DC")
GRILLE = ("plastic", "#242628")
HEADLAMP = ("light", "#FFF0C0")
TAILLAMP = ("light", "#C82824")
TIRE = ("rubber", "#1E2024")
GLASS = ("glass", "#283C48")

WHEEL_D = 620
WHEEL_W = 220
AXLE_Y = 1320
AXLE_Z = WHEEL_D // 2


def build():
    parts = []
    # Boxy sedan lower body (1640 x 4120 x 620 at z=220..840)
    lower_body = s3d.at(s3d.material(s3d.box("lada_lower_body", 1640, 4120, 620), *BODY), z=220)
    parts.append(lower_body)

    # 4 rubber tires seated at z=0
    with s3d.facets(14):
        for i, (wx, wy) in enumerate(((-780, AXLE_Y), (780, AXLE_Y), (-780, -AXLE_Y), (780, -AXLE_Y))):
            tire = s3d.material(s3d.cylinder(f"tire_{i}", WHEEL_D, WHEEL_W), *TIRE)
            parts.append(s3d.at(tire, x=wx - WHEEL_W // 2, y=wy, z=AXLE_Z - WHEEL_D // 2, ry=90))

    # Boxy greenhouse cabin (z=840..1440)
    cabin = s3d.at(s3d.material(s3d.box("lada_cabin", 1460, 1960, 600), *BODY), y=-120, z=840)
    parts.append(cabin)
    # Side & rear window glass panels
    for i, wx in enumerate((-736, 736)):
        parts.append(s3d.at(s3d.material(s3d.box(f"side_glass_{i}", 16, 1680, 420), *GLASS), x=wx, y=-120, z=920))
    parts.append(s3d.at(s3d.material(s3d.box("rear_glass", 1240, 16, 420), *GLASS), y=866, z=920))

    # Chrome roof gutter trim
    parts.append(s3d.at(s3d.material(s3d.box("roof_gutter_trim", 1500, 2000, 24), *TRIM), y=-120, z=1416))

    # Front black grille + round headlamps + rear taillamps
    parts.append(s3d.at(s3d.material(s3d.box("front_grille", 760, 24, 240), *GRILLE), y=-2066, z=480))
    for i, hx in enumerate((-560, 560)):
        parts.append(s3d.at(s3d.material(s3d.box(f"headlamp_{i}", 180, 24, 160), *HEADLAMP), x=hx, y=-2066, z=480))
    for i, tx in enumerate((-620, 620)):
        parts.append(s3d.at(s3d.material(s3d.box(f"taillamp_{i}", 140, 24, 220), *TAILLAMP), x=tx, y=2066, z=480))

    # Hinged trunk lid on revolute joint
    trunk_lid = s3d.at(s3d.material(s3d.box("trunk_lid", 1420, 960, 36), *BODY), y=1460, z=840)
    parts.append(s3d.joint("trunk_hinge", trunk_lid, on=s3d.bbox(lower_body, "+Y+Z"), kind="revolute", axis="X", range=(0, 75)))

    return s3d.assembly("roadtrip_eastern_lada_sedan", *parts)
