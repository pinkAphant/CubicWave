"""Loose chunky roll of masking tape lying flat at z=0 (108x108x48mm)."""
import sand3d as s3d

CREAM = ("plastic", "#EAE0C4")
KRAFT = ("birch", "#A67D52")


def build():
    with s3d.facets(8):
        tape_ring = s3d.at(
            s3d.material(s3d.tube("masking_tape_ring", 108, 76, 48), *CREAM),
            x=0,
            y=0,
            z=0,
        )
        core_ring = s3d.at(
            s3d.material(s3d.tube("kraft_core_ring", 76, 64, 46), *KRAFT),
            x=0,
            y=0,
            z=1,
        )
    return s3d.assembly("desk_tape_roll_masking", tape_ring, core_ring)
