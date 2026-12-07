"""Tri-post marina fender & mooring bollard pier cluster (960x520x1060mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#1E2228")
ACC = ("painted_metal", "#F4B400")
TRIM = ("chrome", "#C8A878")
ROPE = ("fabric", "#C8A97E")
STEEL = ("steel", "#262A30")


def build():
    parts = []
    # Tri-post pier cluster with rubber fender and mooring bollard
    parts.append(s3d.material(s3d.box("slab_1", 960, 520, 80), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.cylinder("post_2", 180, 960), *BODY), x=-340, z=80))
    parts.append(s3d.at(s3d.material(s3d.cylinder("stripe_3", 188, 90), *ACC), x=-340, z=860))
    parts.append(s3d.at(s3d.material(s3d.dome("cap_4", 180, 70), *BODY), x=-340, z=1040))
    parts.append(s3d.at(s3d.material(s3d.cylinder("post_5", 180, 720), *BODY), z=80))
    parts.append(s3d.at(s3d.material(s3d.cylinder("stripe_6", 188, 90), *ACC), z=620))
    parts.append(s3d.at(s3d.material(s3d.dome("cap_7", 180, 70), *BODY), z=800))
    parts.append(s3d.at(s3d.material(s3d.cylinder("post_8", 180, 960), *BODY), x=340, z=80))
    parts.append(s3d.at(s3d.material(s3d.cylinder("stripe_9", 188, 90), *ACC), x=340, z=860))
    parts.append(s3d.at(s3d.material(s3d.dome("cap_10", 180, 70), *BODY), x=340, z=1040))
    parts.append(s3d.at(s3d.material(s3d.torus("rope_11", 210, 32), *ROPE), z=260))
    parts.append(s3d.at(s3d.material(s3d.torus("rope_12", 210, 32), *ROPE), z=308))
    parts.append(s3d.at(s3d.material(s3d.torus("rope_13", 210, 32), *ROPE), z=356))
    return s3d.assembly("yacht_bollard_tripost_pier", *parts)
