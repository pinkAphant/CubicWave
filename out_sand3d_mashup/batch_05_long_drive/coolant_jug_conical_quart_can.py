"""Vintage rusted conical-top 1-quart metal engine oil can with screw spout (105x105x235 mm)."""
import sand3d as s3d

CAN_RED = ("painted_metal", "#9C3226")
CAN_CREAM = ("painted_metal", "#C9B898")
STEEL = ("steel", "#686D72")


def build():
    parts = []
    with s3d.facets(18):
        parts.append(s3d.material(s3d.cylinder("can_base", 105, 145), *CAN_RED))
        parts.append(s3d.at(s3d.material(s3d.cylinder("label_band", 107, 68), *CAN_CREAM), z=42))
        parts.append(s3d.at(s3d.material(s3d.torus("crimp_bot", 105, 6), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.torus("crimp_top", 105, 6), *STEEL), z=142))
        parts.append(s3d.at(s3d.material(s3d.cone("cone_top", 102, 58, d2=26), *STEEL), z=145))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spout_cap", 28, 30), *STEEL), z=202))
    asm = s3d.assembly("coolant_jug_conical_quart_can", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
