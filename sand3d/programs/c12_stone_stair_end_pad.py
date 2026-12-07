"""Ground-conforming 3 m end pad: 0 mm outside to the first 150 mm tread."""
import sand3d as s3d

GROUND_END_TOP_MM = 0
STAIR_END_TOP_MM = 150
STONE = ("concrete", "#9B958A")
PIECE_META = {"colliderMode": "trimesh"}


def build():
    # (vertical Z, run Y): no lip at grade, flush with tread 01 at the stair.
    profile = [(0, -1000), (0, 0), (150, 0)]
    pad = s3d.at(s3d.extrude("ground_conforming_end_pad", s3d.poly(profile), 3000),
                 ry=-90, x=1500)
    s3d.material(pad, *STONE)
    return s3d.assembly("c12_stone_stair_end_pad", pad)


if __name__ == "__main__":
    s3d.export(build(), "delivery/beach-stairs/c12_stone_stair_end_pad.glb")
