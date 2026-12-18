"""Emergency highway roadside flare kit case with hinged lid and three flares."""
import sand3d as s3d

ORANGE = ("plastic", "#D85824")
FLARE_RED = ("painted_metal", "#C82824")
STEEL = ("steel", "#34383E")

CASE_W = 260
CASE_D = 320
CASE_H = 70


def build():
    parts = []
    # Open orange plastic flare case seated at z=0
    base_outer = s3d.at(
        s3d.material(s3d.box("flare_case_base", CASE_W, CASE_D, 48), *ORANGE),
        z=0,
    )
    base_cav = s3d.at(
        s3d.box("flare_case_cavity", CASE_W - 20, CASE_D - 20, 40),
        z=12,
    )
    case_base = s3d.cut(base_outer, base_cav)
    parts.append(case_base)

    # Three cylindrical road flares with wire stands inside cavity
    with s3d.facets(10):
        for i, fx in enumerate((-70, 0, 70)):
            flare = s3d.at(
                s3d.material(s3d.cylinder(f"road_flare_{i + 1}", 24, 140), *FLARE_RED),
                x=fx,
                y=-60,
                z=14,
                rx=-90,
            )
            stand = s3d.at(
                s3d.material(s3d.box(f"flare_stand_{i + 1}", 10, 10, 24), *STEEL),
                x=fx,
                y=60,
                z=12,
            )
            parts.extend([flare, stand])

    # Hinged lid on +Y edge
    lid_panel = s3d.at(
        s3d.material(s3d.box("flare_case_lid", CASE_W, CASE_D, 22), *ORANGE),
        y=0,
        z=48,
    )
    lid_grp = s3d.group("flare_lid_group", lid_panel)
    parts.append(s3d.joint("lid_hinge", lid_grp, on=s3d.bbox(case_base, "+Y+Z"), kind="revolute", axis="X", range=(0, 105)))

    return s3d.assembly("longdrive_roadside_flare_case", *parts)
