"""Rust C12 hazmat skin workbench t3 seated at z=0: yellow and charcoal hazard-striped
tier-3 industrial workbench with vise, pegboard back, and overhead lamp."""
import sand3d as s3d

YELLOW = ("painted_metal", "#e5b822")
CHARCOAL = ("painted_metal", "#2a2d34")
STEEL = ("steel", "#a8abb0")
LAMP = ("light", "#ffe9a8")

W, D, H = 1600, 750, 1100


def build():
    parts = []
    # four legs z=0..820
    for i, (lx, ly) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        parts.append(s3d.material(s3d.at(s3d.box(f"leg_{i}", 60, 60, 820),
                                         x=lx * (W / 2 - 45), y=ly * (D / 2 - 45), z=0), *CHARCOAL))
    # lower shelf z=200..240
    parts.append(s3d.material(s3d.at(s3d.box("lower_shelf", W - 120, D - 120, 40), z=200), *CHARCOAL))
    # main top z=820..880
    parts.append(s3d.material(s3d.at(s3d.box("worktop", W, D, 60), z=820), *YELLOW))
    # hazard stripe band on top front edge z=860..880
    parts.append(s3d.material(s3d.at(s3d.box("hazard_band", W - 40, 20, 20), y=-(D / 2 - 10), z=860), *CHARCOAL))
    # vise on top left
    parts.append(s3d.material(s3d.at(s3d.box("vise_body", 200, 160, 120), x=-W / 2 + 220, y=-D / 2 + 160, z=880), *CHARCOAL))
    parts.append(s3d.material(s3d.at(s3d.box("vise_jaw", 200, 40, 100), x=-W / 2 + 220, y=-D / 2 + 60, z=900), *STEEL))
    # pegboard back z=880..1100
    parts.append(s3d.material(s3d.at(s3d.box("pegboard", W - 200, 30, 220), y=D / 2 - 15, z=880), *CHARCOAL))
    # overhead lamp post + arm + shade
    parts.append(s3d.material(s3d.at(s3d.box("lamp_post", 40, 40, 220), x=W / 2 - 120, y=D / 2 - 60, z=880), *CHARCOAL))
    parts.append(s3d.material(s3d.at(s3d.box("lamp_arm", 40, 200, 30), x=W / 2 - 120, y=D / 2 - 160, z=1070), *CHARCOAL))
    parts.append(s3d.material(s3d.at(s3d.box("lamp_shade", 160, 160, 60), x=W / 2 - 120, y=D / 2 - 260, z=1040), *LAMP))
    return s3d.assembly("c12_hazard_workbench_t3", *parts)
