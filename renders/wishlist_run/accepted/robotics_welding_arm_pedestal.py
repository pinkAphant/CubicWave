"""6-axis industrial robotic welding arm on floor pedestal seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#3C4044")
ORANGE = ("painted_metal", "#D45A22")
COPPER = ("copper", "#C67B48")


def build():
    parts = []
    with s3d.facets(16):
        parts.append(s3d.material(s3d.cylinder("pedestal_base", 680, 120), *STEEL))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_column", 360, 620), *STEEL), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("shoulder_turret", 320, 220), *ORANGE), z=740))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lower_boom", 140, 520), *ORANGE), x=60, z=860, ry=68))
        parts.append(s3d.at(s3d.material(s3d.cylinder("elbow_joint", 180, 200), *STEEL), x=520, z=1180, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("upper_boom", 110, 420), *ORANGE), x=560, z=1260, ry=-55))
        parts.append(s3d.at(s3d.material(s3d.cylinder("wrist_torch", 70, 260), *COPPER), x=720, z=1220, ry=25))
    return s3d.assembly("robotics_welding_arm_pedestal", *parts)
