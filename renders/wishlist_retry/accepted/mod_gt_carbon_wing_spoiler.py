"""High-mount GT wing spoiler with swan-neck uprights, 1580x340x360 mm."""
import sand3d as s3d

BLADE = ("plastic", "#242628")
ALU = ("aluminium", "#C4CCD2")


def build():
    parts = []
    # cambered airfoil blade: 1580 wide, 340 deep, 26 thick, top at z=360
    blade = s3d.material(s3d.box("wing_airfoil_blade", 1580, 340, 26), *BLADE)
    blade = s3d.at(blade, z=334)
    blade = s3d.chamfer(blade, 12, edges="all")
    parts.append(blade)
    # twin endplates rising to z=360
    for sx, tag in ((-1, "left"), (1, "right")):
        ep = s3d.material(s3d.box(f"wing_endplate_{tag}", 14, 340, 120), *BLADE)
        ep = s3d.chamfer(ep, 6, edges="all")
        ep = s3d.at(ep, x=sx * 783, z=240)
        parts.append(ep)
    # swan-neck uprights: vertical stem + horizontal top arm reaching the blade
    for sx, tag in ((-1, "left"), (1, "right")):
        stem = s3d.material(s3d.box(f"wing_upright_stem_{tag}", 24, 60, 320), *ALU)
        stem = s3d.at(stem, x=sx * 420, z=0)
        arm = s3d.material(s3d.box(f"wing_upright_arm_{tag}", 24, 220, 24), *ALU)
        arm = s3d.at(arm, x=sx * 420, y=-60, z=316)
        parts += [stem, arm]
    return s3d.assembly("mod_gt_carbon_wing_spoiler", *parts)
