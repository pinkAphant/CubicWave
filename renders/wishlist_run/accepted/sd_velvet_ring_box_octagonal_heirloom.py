"""Octagonal navy velvet heirloom ring box with brass ring and hinged lid."""
import sand3d as s3d

WIDTH = 100
DEPTH = 100
BASE_H = 42
LID_H = 36

VELVET = ("velvet", "#1E385A")
FABRIC = ("fabric", "#F0E8DC")
BRASS = ("brass", "#D6A83A")


def build():
    with s3d.facets(8):
        base = s3d.at(
            s3d.material(s3d.cylinder("octagonal_velvet_base", WIDTH, BASE_H), *VELVET),
            z=0,
        )
        cushion = s3d.at(
            s3d.material(s3d.cylinder("fabric_slotted_cushion", 76, 14), *FABRIC),
            z=BASE_H,
        )
        ring = s3d.at(
            s3d.material(s3d.torus("brass_heirloom_ring", 24, 10), *BRASS),
            x=0,
            y=0,
            z=BASE_H + 14,
        )
        lid = s3d.at(
            s3d.material(s3d.cylinder("octagonal_velvet_lid", WIDTH, LID_H), *VELVET),
            z=BASE_H,
        )

    lid_group = s3d.group("ring_lid_group", lid)
    s3d.joint(
        "ring_lid_hinge",
        lid_group,
        on=s3d.bbox(base, "+Y+Z"),
        kind="revolute",
        axis="X",
        range=(0, 105),
    )

    return s3d.assembly("sd_velvet_ring_box_octagonal_heirloom", base, cushion, ring, lid_group)
