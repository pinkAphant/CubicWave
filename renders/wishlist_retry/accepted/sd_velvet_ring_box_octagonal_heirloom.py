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
        base_outer = s3d.at(
            s3d.material(s3d.extrude("octagonal_base", s3d.polygon(8, WIDTH), BASE_H), *VELVET),
            z=0,
        )
        base_cav = s3d.at(
            s3d.extrude("base_cavity_tool", s3d.polygon(8, 82), 28),
            z=14,
        )
        base = s3d.cut(base_outer, base_cav)

    cushion = s3d.at(
        s3d.material(s3d.box("ring_cushion", 56, 56, 16), *FABRIC),
        z=14,
    )

    with s3d.facets(8):
        ring = s3d.at(
            s3d.material(s3d.torus("brass_ring", 24, 10), *BRASS),
            x=0,
            y=0,
            z=30,
            rx=90,
        )

    with s3d.facets(8):
        lid_outer = s3d.at(
            s3d.material(s3d.extrude("octagonal_lid", s3d.polygon(8, WIDTH), LID_H), *VELVET),
            z=BASE_H,
        )
        lid_cav = s3d.at(
            s3d.extrude("lid_cavity_tool", s3d.polygon(8, 82), 22),
            z=BASE_H,
        )
        lid = s3d.cut(lid_outer, lid_cav)

    lid_grp = s3d.group("ring_lid_group", lid)
    s3d.joint(
        "ring_lid_hinge",
        lid_grp,
        on=s3d.bbox(base, "+Y+Z"),
        kind="revolute",
        axis="X",
        range=(0, 105),
    )

    return s3d.assembly("sd_velvet_ring_box_octagonal_heirloom", base, cushion, ring, lid_grp)
