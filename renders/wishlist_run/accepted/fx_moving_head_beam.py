"""Club painted_metal moving-head beam fixture seated at z=0 with dual-arm yoke, motorized drum head, and light front lens."""
import sand3d as s3d

BODY = ("painted_metal", "#22252A")
LENS = ("light", "#48E8FF")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_foot", 280, 24), *BODY), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("yoke_arm_l", 32, 220), *BODY), x=-120, z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("yoke_arm_r", 32, 220), *BODY), x=120, z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("motor_drum", 180, 220), *BODY), z=240))
        parts.append(s3d.at(s3d.material(s3d.cylinder("front_lens", 140, 24), *LENS), y=-90, z=350, rx=90))
    asm = s3d.assembly("fx_moving_head_beam", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
