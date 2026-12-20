"""Sword-Cutting Tatami Stand 460x460x1260 mm seated at z=0: oak cross-base spike holding a rolled reed mat bundle sliced diagonally."""
import sand3d as s3d

OAK = ("oak", "#6E482C")
SAND = ("sand", "#C8B278")
STEEL = ("brushed_steel", "#AEB6BE")


def build():
    parts = []
    # Cross base seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("base_x", 460, 90, 48), *OAK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("base_y", 90, 460, 48), *OAK), z=0))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("spike_post", 64, 1080), *OAK), z=48))
        parts.append(s3d.at(s3d.material(s3d.cone("spike_cap", 64, 132, d2=0), *STEEL), z=1128))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mat_bundle", 240, 420), *SAND), z=640))
    return s3d.assembly("training_bamboo_cutting_stand", *parts)
