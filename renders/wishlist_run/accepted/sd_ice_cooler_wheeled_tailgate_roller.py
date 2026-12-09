"""Heavy-duty wheeled rotomolded tailgate cooler with twin wheels and tow handle."""
import sand3d as s3d

BLUE = ("plastic", "#2452B8")
RUBBER = ("rubber", "#1E2024")
STEEL = ("steel", "#B0B8C0")
WHITE = ("plastic", "#F2F4F8")


def build():
    parts = []
    # Twin rubber wheels at z=0 (rx=90 centers Z at 0, so translate z=110)
    with s3d.facets(10):
        for side, wx in [("left", -320), ("right", 320)]:
            wheel = s3d.at(
                s3d.material(s3d.cylinder(f"cooler_wheel_{side}", 220, 48), *RUBBER),
                x=wx,
                y=0,
                z=110,
                rx=90,
            )
            parts.append(wheel)

    # Thick-walled hollow chest (720 x 440 x 340 at z=100..440)
    chest_outer = s3d.at(s3d.material(s3d.box("cooler_chest", 720, 440, 340), *BLUE), z=100)
    chest_cav = s3d.at(s3d.box("cooler_cavity", 660, 380, 300), z=140)
    chest = s3d.cut(chest_outer, chest_cav)
    parts.append(chest)

    # Telescoping steel tow handle on -X end (x=-360..-320)
    for side, hy in [("front", -140), ("rear", 140)]:
        strut = s3d.at(
            s3d.material(s3d.box(f"tow_strut_{side}", 40, 24, 320), *STEEL),
            x=-340,
            y=hy,
            z=140,
        )
        parts.append(strut)
    tow_bar = s3d.at(
        s3d.material(s3d.box("tow_handle_bar", 36, 304, 36), *STEEL),
        x=-340,
        y=0,
        z=444,
    )
    parts.append(tow_bar)

    # Hinged lid (z=440..480)
    lid_panel = s3d.at(s3d.material(s3d.box("cooler_lid_panel", 720, 440, 28), *BLUE), z=440)
    lid_handle = s3d.at(s3d.material(s3d.box("cooler_lid_handle", 140, 32, 12), *WHITE), x=220, y=-224, z=450)
    lid_grp = s3d.group("cooler_lid_group", lid_panel, lid_handle)
    s3d.joint(
        "lid_hinge",
        lid_grp,
        on=s3d.bbox(chest, "+Y+Z"),
        kind="revolute",
        axis="X",
        range=(0, 95),
    )
    parts.append(lid_grp)

    return s3d.assembly("sd_ice_cooler_wheeled_tailgate_roller", *parts)
