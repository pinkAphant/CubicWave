"""480x480x740 mm stylized low-poly laser fx (moving head beam) seated at z=0."""
import sand3d as s3d

BASE = ("painted_metal", "#1d2024")
HEAD = ("plastic", "#2c3036")
EMITTER = ("light", "#d8f0ff")


def build():
    parts = []
    # Weighted base plate seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("base_plate", 480, 480, 48), *BASE), z=0))
    # Dual-arm yoke holding rotating barrel head
    parts.append(s3d.at(s3d.material(s3d.box("yoke_arm_l", 48, 120, 320), *BASE), x=-160, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("yoke_arm_r", 48, 120, 320), *BASE), x=160, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("yoke_bridge", 368, 120, 48), *BASE), z=340))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("rotating_barrel_head", 180, 320), *HEAD), z=420, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("collimating_lens", 140, 36), *EMITTER), x=160, z=420, ry=90))
    return s3d.assembly("ev_laser_fx_moving_head_beam", *parts)
