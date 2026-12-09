"""Jeweler's bench block with miniature horn anvil, ring mandrel, and brass hammer."""
import sand3d as s3d

OAK = ("oak", "#8C522B")
STEEL = ("steel", "#B8C0C8")
CHROME = ("chrome", "#DCE2E8")
BRASS = ("brass", "#E0B43E")


def build():
    parts = []
    # Oak bench block base (220 x 140 x 24 at z=0)
    parts.append(s3d.at(s3d.material(s3d.box("oak_bench_block", 220, 140, 24), *OAK), z=0))

    # Miniature horn anvil (steel)
    with s3d.facets(8):
        anvil_base = s3d.at(s3d.material(s3d.box("mini_anvil_base", 64, 48, 18), *STEEL), x=-64, y=16, z=24)
        anvil_face = s3d.at(s3d.material(s3d.box("mini_anvil_face", 76, 54, 26), *STEEL), x=-64, y=16, z=42)
        anvil_horn = s3d.at(s3d.material(s3d.cone("mini_anvil_horn", 28, 56, d2=8), *STEEL), x=-26, y=16, z=52, ry=90)
        parts.extend([anvil_base, anvil_face, anvil_horn])

    # Graduated chrome ring mandrel
    with s3d.facets(8):
        mandrel_base = s3d.at(s3d.material(s3d.cylinder("ring_mandrel_base", 36, 14), *CHROME), x=24, y=24, z=24)
        mandrel_cone = s3d.at(s3d.material(s3d.cone("ring_mandrel_cone", 22, 56, d2=6), *CHROME), x=24, y=24, z=38)
        parts.extend([mandrel_base, mandrel_cone])

    # Brass chasing hammer lying on the block
    hammer_head = s3d.at(s3d.material(s3d.box("brass_hammer_head", 46, 18, 18), *BRASS), x=56, y=-34, z=24)
    hammer_handle = s3d.at(s3d.material(s3d.box("brass_hammer_handle", 96, 12, 12), *OAK), x=118, y=-34, z=24)
    parts.extend([hammer_head, hammer_handle])

    return s3d.assembly("hobby_jewelry_bench_anvil_pin", *parts)
