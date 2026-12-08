"""Carved granite Celtic ring high-cross with stepped plinth and knotwork bosses."""
import sand3d as s3d

GRANITE = ("rock", "#8C8E8C")
CONCRETE = ("concrete", "#8C8E8C")
MOSS = ("moss", "#5A7048")


def build():
    parts = []
    # Stepped concrete plinth seated at z=0
    step1 = s3d.at(s3d.material(s3d.box("plinth_step_1", 680, 360, 120), *CONCRETE), z=0)
    step2 = s3d.at(s3d.material(s3d.box("plinth_step_2", 520, 280, 110), *CONCRETE), z=120)
    parts.extend([step1, step2])

    # Carved granite cross shaft (z=230..1850)
    shaft = s3d.at(s3d.material(s3d.box("cross_shaft", 180, 140, 1620), *GRANITE), z=230)
    cross_arm = s3d.at(s3d.material(s3d.box("cross_transom", 620, 140, 190), *GRANITE), z=1280)
    parts.extend([shaft, cross_arm])

    # Celtic ring connecting transom arms
    with s3d.facets(12):
        celtic_ring = s3d.at(
            s3d.material(s3d.torus("celtic_ring", 420, 56), *GRANITE),
            y=-10, z=1375, rx=90,
        )
        parts.append(celtic_ring)

    # Raised knotwork bosses at cross intersections and arm ends
    for bx in (-280, 280):
        parts.append(s3d.at(s3d.material(s3d.box(f"knot_boss_{bx}", 48, 160, 190), *MOSS), x=bx, z=1280))
    parts.append(s3d.at(s3d.material(s3d.box("center_boss", 120, 160, 120), *MOSS), z=1315))

    return s3d.assembly("wf_euro_stpat_celtic_high_cross", *parts)
