"""Open orange marine distress flare-kit storage case with break-action pistol and four flare cartridges."""
import sand3d as s3d

ORANGE = ("plastic", "#D45A22")
DARK = ("plastic", "#22252A")
FLARE_RED = ("plastic", "#C43228")
BRASS = ("painted_metal", "#B82E26")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    parts = []
    # Open waterproof case (340 x 260 x 115)
    case_bot = s3d.at(s3d.material(s3d.box("case_bottom", 340, 260, 48), *ORANGE), z=0)
    case_lid = s3d.at(s3d.material(s3d.box("case_lid_open", 340, 260, 24), *ORANGE), y=130, z=91, rx=72)
    parts.extend([case_bot, case_lid])

    # Break-action flare pistol resting inside
    with s3d.facets(8):
        barrel = s3d.at(s3d.material(s3d.cylinder("flare_barrel", 26, 145), *STEEL), x=-115, y=-45, z=62, ry=90)
        parts.append(barrel)
    grip = s3d.at(s3d.material(s3d.box("flare_grip", 32, 24, 58), *DARK), x=-25, y=-45, z=18, ry=-18)
    parts.append(grip)

    # Four 12-gauge flare cartridges
    with s3d.facets(12):
        for i in range(4):
            fx = 25 + i * 32
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"flare_shell_{i}", 22, 68), *BRASS), x=fx, y=45, z=48))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"flare_nose_{i}", 20, 18), *FLARE_RED), x=fx, y=45, z=116))

    return s3d.assembly("salvage_flare_gun_case", *parts)
