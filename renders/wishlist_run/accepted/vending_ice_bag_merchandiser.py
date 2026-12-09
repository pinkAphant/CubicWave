"""Roadside gas-station bagged-ice merchandiser freezer."""
import sand3d as s3d

CREAM = ("painted_metal", "#DCD8CC")
BLUE = ("painted_metal", "#2E5A88")
STEEL = ("steel", "#262A30")
CHROME = ("chrome", "#D2D8DE")
LIGHT = ("light", "#E8F4FF")


def build():
    parts = []
    # Insulated steel box (1250 x 780 x 1750)
    parts.append(s3d.at(s3d.material(s3d.box("freezer_body", 1250, 780, 1750), *CREAM), y=20, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("top_condenser_cage", 1180, 120, 220), *STEEL), y=-390, z=1500))
    parts.append(s3d.at(s3d.material(s3d.box("interior_light_bar", 1080, 30, 40), *LIGHT), y=-380, z=1420))

    # Twin slanted blue front access doors on revolute X joints
    for side, dx, jname in [("left", -285, "ice_door_l"), ("right", 285, "ice_door_r")]:
        door_panel = s3d.at(s3d.material(s3d.box(f"ice_door_{side}", 550, 44, 1180), *BLUE), x=dx, y=-385, z=120)
        handle = s3d.at(s3d.material(s3d.box(f"ice_handle_{side}", 28, 28, 260), *CHROME), x=dx + (220 if side == "left" else -220), y=-412, z=620)
        grp = s3d.group(f"ice_door_grp_{side}", door_panel, handle)
        parts.append(s3d.joint(jname, grp, on=s3d.bbox(parts[0], "-X-Y-Z"), kind="revolute", axis="X", range=(0, 85)))

    return s3d.assembly("vending_ice_bag_merchandiser", *parts)
