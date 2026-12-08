"""Sword-Cutting Tatami Stand 460x460x1260 mm seated at z=0: oak cross-base spike holding a rolled reed mat bundle sliced diagonally."""
import sand3d as s3d

OAK = ("oak", "#6E482C")
SAND = ("sand", "#C8B278")
STEEL = ("brushed_steel", "#AEB6BE")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.box("cross_base_x", 460, 90, 60), *OAK))
        parts.append(s3d.material(s3d.box("cross_base_y", 90, 460, 60), *OAK))
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_spike", 44, 1200), *OAK), z=60))
        parts.append(s3d.at(s3d.material(s3d.cylinder("rolled_mat", 220, 420), *SAND), z=620))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mat_collar", 240, 40), *STEEL), z=620))
    return s3d.assembly("training_bamboo_cutting_stand", *parts)
