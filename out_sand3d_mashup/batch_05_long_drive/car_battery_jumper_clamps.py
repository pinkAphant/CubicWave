"""Roadside 12V car battery with alligator jumper clamps attached and coiled cables (420x250x245 mm)."""
import sand3d as s3d

CASE = ("plastic", "#282A2E")
RED_WIRE = ("rubber", "#C22A24")
BLK_WIRE = ("rubber", "#1C1E20")
COPPER = ("copper", "#C67B48")


def build():
    parts = []
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("bat_case", 255, 175, 195), *CASE), 6), x=-70, z=0))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("post_p", 20, 26), *COPPER), x=-160, y=-50, z=192))
        parts.append(s3d.at(s3d.material(s3d.cylinder("post_n", 20, 26), *COPPER), x=20, y=-50, z=192))
    # Alligator clamps gripping the terminals
    parts.append(s3d.at(s3d.material(s3d.box("clamp_red", 24, 72, 26), *RED_WIRE), x=-160, y=-75, z=205, rx=20))
    parts.append(s3d.at(s3d.material(s3d.box("clamp_blk", 24, 72, 26), *BLK_WIRE), x=20, y=-75, z=205, rx=20))
    # Coiled jumper cables resting on the ground next to battery
    with s3d.facets(18):
        parts.append(s3d.at(s3d.material(s3d.torus("coil_red_1", 130, 14), *RED_WIRE), x=125, y=20, z=0))
        parts.append(s3d.at(s3d.material(s3d.torus("coil_blk_1", 122, 14), *BLK_WIRE), x=128, y=22, z=14))
        parts.append(s3d.at(s3d.material(s3d.torus("coil_red_2", 116, 14), *RED_WIRE), x=124, y=18, z=28))
    asm = s3d.assembly("car_battery_jumper_clamps", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
