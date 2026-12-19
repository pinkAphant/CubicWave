"""Carved granite Celtic ring high cross with stepped plinth and knotwork bosses."""
import sand3d as s3d

GRANITE = ("rock", "#8C8E8C")
MOSS = ("moss", "#586B42")

WIDTH = 680
DEPTH = 360
HEIGHT = 1850


def build():
    parts = []
    # Stepped concrete/granite plinth seated at z=0
    step1 = s3d.at(s3d.material(s3d.box("plinth_step_1", WIDTH, DEPTH, 120), *GRANITE), z=0)
    step2 = s3d.at(s3d.material(s3d.box("plinth_step_2", 520, 280, 110), *GRANITE), z=120)
    parts.extend([step1, step2])

    # Cross stem (z=230..1850)
    stem = s3d.at(s3d.material(s3d.box("cross_stem", 150, 130, 1620), *GRANITE), z=230)
    # Cross arms (z=1220..1420)
    arms = s3d.at(s3d.material(s3d.box("cross_arms", WIDTH, 120, 200), *GRANITE), z=1220)
    parts.extend([stem, arms])

    # Celtic ring halo connecting stem and arms
    with s3d.facets(12):
        ring = s3d.at(s3d.material(s3d.torus("celtic_ring", 420, 56), *GRANITE), y=-20, z=1320, rx=90)
        parts.append(ring)

    # Raised knotwork bosses on cross face
    for bz in (420, 780, 1140):
        boss = s3d.at(s3d.material(s3d.box(f"knot_boss_{bz}", 96, 24, 96), *MOSS), y=-72, z=bz)
        parts.append(boss)

    return s3d.assembly("wf_euro_stpat_celtic_high_cross", *parts)
