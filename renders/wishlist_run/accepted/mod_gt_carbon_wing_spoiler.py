"""High-mount GT wing spoiler with swan-neck uprights and endplates."""
import sand3d as s3d

PLASTIC = ("plastic", "#242628")
ALU = ("aluminium", "#c4ccd2")


def build():
    parts = []
    # Twin swan-neck aluminium uprights seated at z=0
    for side, sx in [("left", -1), ("right", 1)]:
        foot = s3d.at(s3d.material(s3d.box(f"upright_foot_{side}", 44, 120, 16), *ALU), x=sx * 420, z=0)
        stem = s3d.at(s3d.material(s3d.box(f"upright_stem_{side}", 32, 36, 220), *ALU), x=sx * 420, y=20, z=16)
        neck = s3d.at(s3d.material(s3d.box(f"upright_neck_{side}", 32, 110, 24), *ALU), x=sx * 420, y=-15, z=236)
        parts.extend([foot, stem, neck])

    # Cambered airfoil blade (340 mm deep)
    blade = s3d.at(
        s3d.material(s3d.box("wing_blade", 1460, 340, 24), *PLASTIC),
        y=-20, z=260, rx=-8,
    )
    parts.append(blade)

    # Twin endplates (total width 1580 mm)
    for side, sx in [("left", -1), ("right", 1)]:
        plate = s3d.at(
            s3d.material(s3d.box(f"endplate_{side}", 20, 340, 100), *PLASTIC),
            x=sx * 780, y=-20, z=220,
        )
        parts.append(plate)

    return s3d.assembly("mod_gt_carbon_wing_spoiler", *parts)
