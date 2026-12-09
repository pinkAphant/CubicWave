"""Rotating Arm Sparring Dummy 840x560x1640 mm seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#6E482C")
FABRIC = ("fabric", "#C8B088")
STEEL = ("steel", "#7C848C")


def build():
    parts = []
    # Weighted oak cross-base post at z=0
    cross_x = s3d.at(s3d.material(s3d.box("base_cross_x", 840, 120, 60), *OAK), z=0)
    cross_y = s3d.at(s3d.material(s3d.box("base_cross_y", 120, 560, 60), *OAK), z=0)
    post = s3d.at(s3d.material(s3d.box("dummy_post", 140, 140, 1080), *OAK), z=60)
    parts.extend([cross_x, cross_y, post])

    # Stuffed fabric torso & padded swing arm
    with s3d.facets(8):
        torso = s3d.at(s3d.material(s3d.cylinder("fabric_torso", 360, 520), *FABRIC), z=720)
        arm = s3d.at(s3d.material(s3d.cylinder("swing_arm", 110, 560), *FABRIC), x=-280, z=1140, ry=90)
        helm = s3d.at(s3d.material(s3d.cylinder("pot_helm", 240, 260), *STEEL), z=1240)
        parts.extend([torso, arm, helm])

    return s3d.assembly("training_rotating_knight_dummy", *parts)
