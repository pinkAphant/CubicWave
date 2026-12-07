"""Pair of weathered roadside spare tires stacked flat with slight offset (640x640x385 mm)."""
import sand3d as s3d

TIRE_A = ("rubber", "#232527")
TIRE_B = ("rubber", "#2C2B29")
RIM_A = ("painted_metal", "#7C6E60")
RIM_B = ("painted_metal", "#4C5866")


def build():
    parts = []
    with s3d.facets(22):
        # Bottom larger truck tire
        parts.append(s3d.material(s3d.tube("bot_tire", 640, 380, 205), *TIRE_A))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bot_rim", 386, 175), *RIM_A), z=15))
        # Top smaller sedan tire offset slightly
        parts.append(s3d.at(s3d.material(s3d.tube("top_tire", 560, 330, 180), *TIRE_B), x=28, y=-22, z=205))
        parts.append(s3d.at(s3d.material(s3d.cylinder("top_rim", 336, 150), *RIM_B), x=28, y=-22, z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("top_hub", 95, 28), *RIM_A), x=28, y=-22, z=362))
    asm = s3d.assembly("spare_wheel_dual_stack", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
