"""1500 mm gangway, 3000 mm run, 600 mm rise; endpoint tops exactly 200/800 mm."""
import math
import sand3d as s3d

TIMBER = ("pine", "#8a6845")
STEEL = ("brushed_steel", "#7f8c91")
ANGLE = math.degrees(math.atan2(600, 3000))
LENGTH = math.hypot(3000, 600)
COS = math.cos(math.radians(ANGLE))
PIECE_META = {"colliderMode": "convexHull", "scene_extras": {"lowerTopMm": 200, "upperTopMm": 800, "runMm": 3000, "riseMm": 600}}

def build():
    ramp = s3d.material(s3d.at(s3d.box("gangway_deck", 1300, LENGTH, 100), y=0, z=450 - 50 * COS, rx=ANGLE, anchor="center"), *TIMBER)
    shoe = s3d.material(s3d.at(s3d.box("lower_contact_shoe", 1300, 120, 200), y=-1440), *STEEL)
    parts = [ramp, shoe]
    for sx, side in ((-1, "left"), (1, "right")):
        x = sx * 675
        for sy, end, base in ((-1, "lower", 200), (1, "upper", 800)):
            parts.append(s3d.material(s3d.at(s3d.box(f"rail_post_{side}_{end}", 100, 100, 900), x=x, y=sy * 1400, z=base), *STEEL))
        parts.append(s3d.material(s3d.at(s3d.box(f"handrail_{side}", 150, LENGTH, 60), x=x, z=1350 - 30 * COS, rx=ANGLE, anchor="center"), *STEEL))
    return s3d.assembly("dock_gangway_1500x3000", *parts)

if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/dock_gangway_1500x3000.glb")
