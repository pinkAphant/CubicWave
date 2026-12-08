"""Emergency highway roadside flare kit with hinged lid and three flares."""
import sand3d as s3d

ORANGE = ("plastic", "#D85824")
FLARE_RED = ("painted_metal", "#C82824")
STEEL = ("steel", "#3A3F45")

CASE_W = 260
CASE_D = 320
CASE_H = 70


def build():
    parts = []
    # Open orange plastic flare case seated at z=0
    base = s3d.at(s3d.material(s3d.box("flare_case_base", CASE_W, CASE_D, 44), *ORANGE), z=0)
    parts.append(base)

    # Three cylindrical road flares resting inside the open case
    with s3d.facets(10):
        for i, fx in enumerate((-70, 0, 70)):
            flare = s3d.at(
                s3d.material(s3d.cylinder(f"road_flare_{i}", 28, 220), *FLARE_RED),
                x=fx,
                y=-40,
                z=14,
                rx=90,
            )
            parts.append(flare)
            # Wire stand under each flare connecting to case floor
            stand = s3d.at(
                s3d.material(s3d.box(f"flare_stand_{i}", 16, 16, 14), *STEEL),
                x=fx,
                y=40,
                z=0,
            )
            parts.append(stand)

    # Hinged lid opened 105 degrees toward +Y
    lid_panel = s3d.at(s3d.material(s3d.box("flare_case_lid", CASE_W, CASE_D, 16), *ORANGE), y=CASE_D, z=44)
    lid_grp = s3d.group("flare_lid_group", lid_panel)
    lid_joint = s3d.joint(
        "lid_hinge",
        lid_grp,
        on=s3d.bbox(base, "+Y+Z"),
        kind="revolute",
        axis="X",
        range=(0, 110),
    )
    parts.append(lid_joint)

    return s3d.assembly("longdrive_roadside_flare_case", *parts)
