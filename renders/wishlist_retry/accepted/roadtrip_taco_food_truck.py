"""2220x5840x2640 mm street-food taco truck seated at z=0."""
import sand3d as s3d

ORANGE = ("painted_metal", "#E89824")
TEAL = ("painted_metal", "#2A8468")
STEEL = ("brushed_steel", "#C4CCD2")
RUBBER = ("rubber", "#1E2024")
SIGN = ("light", "#FFE88A")


def build():
    parts = []
    # 4 chunky wheels (220 dia x 160 wide) at z=0
    with s3d.facets(14):
        for i, (wx, wy) in enumerate(((-920, -1680), (920, -1680), (-920, 1680), (920, 1680))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"wheel_{i}", 440, 160), *RUBBER), x=wx - 80, y=wy, z=220, ry=90))

    # Box truck chassis & cab
    parts.append(s3d.at(s3d.material(s3d.box("chassis", 1840, 5680, 220), *ORANGE), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("cab_body", 2040, 1420, 1080), *ORANGE), y=-2100, z=440))
    parts.append(s3d.at(s3d.material(s3d.box("windshield", 1760, 40, 560), "glass", "#283848"), y=-2810, z=940))
    parts.append(s3d.at(s3d.material(s3d.box("front_hood", 1920, 620, 340), *ORANGE), y=-2560, z=620))

    # Main cargo box (z=440..2340)
    parts.append(s3d.at(s3d.material(s3d.box("cargo_box", 2120, 3680, 1900), *ORANGE), y=960, z=440))
    parts.append(s3d.at(s3d.material(s3d.box("roof_ac", 960, 1120, 300), *STEEL), y=1200, z=2340))

    # Serving window cutout + stainless counter shelf
    parts.append(s3d.at(s3d.material(s3d.box("counter_shelf", 360, 2240, 60), *STEEL), x=1180, y=960, z=1140))

    # Fold-out serving awning on revolute hinge
    awning = s3d.at(s3d.material(s3d.box("awning_canopy", 1120, 2440, 60), *TEAL), x=1620, y=960, z=1960)
    parts.append(s3d.joint("awning_hinge", awning, on=s3d.bbox(parts[-2], "+X+Z"), kind="revolute", axis="Y", range=(0, 95)))

    # Glowing menu sign on roof
    parts.append(s3d.at(s3d.material(s3d.box("menu_sign", 1420, 120, 320), *SIGN), y=-420, z=2340))

    return s3d.assembly("roadtrip_taco_food_truck", *parts)
