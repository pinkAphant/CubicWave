"""43-inch flatscreen TV on twin blade feet, screen facing -Y (970x220x620 mm)."""
import sand3d as s3d

STEEL = ("brushed_steel", "#363B40")
HOUSING = ("glossy_plastic", "#1E2126")
GLASS = ("glass", "#14191F")


def build():
    parts = []
    # Twin steel blade feet, full 220mm depth
    for i, lx in enumerate((-320, 320)):
        leg = s3d.material(s3d.box("blade_foot_%d" % i, 40, 220, 65), *STEEL)
        leg = s3d.at(leg, x=lx, z=0)
        leg = s3d.chamfer(leg, 6)
        parts.append(leg)
    # Slim chamfered display housing, embedded over feet
    housing = s3d.material(s3d.box("display_housing", 970, 58, 560), *HOUSING)
    housing = s3d.at(housing, z=60)
    housing = s3d.chamfer(housing, 8)
    parts.append(housing)
    # Stepped lower electronics hump on back (+Y)
    hump = s3d.material(s3d.box("electronics_hump", 500, 40, 90), *HOUSING)
    hump = s3d.at(hump, y=40, z=70)
    hump = s3d.chamfer(hump, 6)
    parts.append(hump)
    # Inset dark screen glass, facing -Y
    screen = s3d.material(s3d.box("screen_glass", 940, 12, 525), *GLASS)
    screen = s3d.at(screen, y=-25, z=80)
    parts.append(screen)
    return s3d.assembly("flatscreen_tv_43in_stand", *parts)
