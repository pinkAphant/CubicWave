"""Turned oak center post with 6 curved pegs hanging braided salted pretzels."""
import sand3d as s3d

WIDTH = 320
DEPTH = 320
HEIGHT = 540

OAK = ("oak", "#7A4C2A")
PRETZEL = ("oak", "#B87438")
SALT = ("snow", "#F4F4EE")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("turned_base", 220, 36), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_collar", 140, 24), *OAK), z=36))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_post", 48, HEIGHT - 36), *OAK), z=36))
        parts.append(s3d.at(s3d.material(s3d.sphere("post_finial", 48), *OAK), z=HEIGHT - 48))

    for i in range(6):
        angle = i * 60
        parts.append(s3d.at(s3d.material(s3d.box(f"peg_arm_{i}", 110, 16, 16), *OAK), z=220 + (i % 3) * 70, rz=angle))
        parts.append(s3d.at(s3d.material(s3d.box(f"pretzel_{i}", 72, 24, 72), *PRETZEL), x=124, z=160 + (i % 3) * 70, rz=angle))
        parts.append(s3d.at(s3d.material(s3d.box(f"salt_{i}", 24, 28, 12), *SALT), x=124, z=232 + (i % 3) * 70, rz=angle))

    return s3d.assembly("wf_euro_pretzel_tree_rack", *parts)
