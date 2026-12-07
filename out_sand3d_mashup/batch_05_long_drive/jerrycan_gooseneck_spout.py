"""Weathered blue 20L steel jerrycan fitted with an extended clamp-on flexible pouring spout (490x165x610 mm)."""
import sand3d as s3d

BLUE_RUST = ("painted_metal", "#335470")
GALV = ("brushed_steel", "#8C9298")
RUBBER = ("rubber", "#282A2C")


def build():
    parts = []
    body = s3d.chamfer(s3d.material(s3d.box("can_body", 340, 165, 388), *BLUE_RUST), 14)
    parts.append(s3d.at(body, x=-55, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("handle_top", 180, 96, 18), *BLUE_RUST), x=-88, z=446))
    parts.append(s3d.at(s3d.material(s3d.box("handle_l", 18, 96, 62), *BLUE_RUST), x=-170, z=388))
    parts.append(s3d.at(s3d.material(s3d.box("handle_r", 18, 96, 62), *BLUE_RUST), x=-6, z=388))
    # Clamp-on nozzle base + segmented flexible gooseneck
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("clamp_base", 58, 36), *RUBBER), x=68, z=382, ry=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("neck_seg1", 34, 95), *GALV), x=85, z=412, ry=28))
        parts.append(s3d.at(s3d.material(s3d.cylinder("neck_seg2", 30, 105), *GALV), x=128, z=492, ry=46))
        parts.append(s3d.at(s3d.material(s3d.cone("neck_tip", 28, 75, d2=18), *GALV), x=198, z=560, ry=64))
        parts.append(s3d.at(s3d.material(s3d.cylinder("breather_tube", 10, 85), *RUBBER), x=60, y=24, z=410, ry=22))
    asm = s3d.assembly("jerrycan_gooseneck_spout", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
