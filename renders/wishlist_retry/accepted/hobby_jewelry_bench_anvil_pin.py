"""Jeweler's bench block with miniature horn anvil, ring mandrel, and brass hammer."""
import sand3d as s3d

OAK = ("oak", "#8C522B")
STEEL = ("steel", "#B8C0C8")
CHROME = ("chrome", "#DCE2E8")
BRASS = ("brass", "#E0B43E")


def build():
    parts = []
    # Oak base block (220 x 140 x 24 at z=0)
    parts.append(s3d.at(s3d.material(s3d.box("oak_bench_base", 220, 140, 24), *OAK), z=0))

    # Miniature horn anvil (100 x 60 x 56 at x=-50, z=24)
    anvil_base = s3d.at(s3d.material(s3d.box("mini_anvil_base", 100, 60, 18), *STEEL), x=-50, z=24)
    anvil_face = s3d.at(s3d.material(s3d.box("mini_anvil_face", 72, 44, 24), *STEEL), x=-50, z=42)
    with s3d.facets(8):
        anvil_horn = s3d.at(s3d.material(s3d.cone("mini_anvil_horn", 24, 48, d2=6), *STEEL), x=-14, z=52, ry=90)
    parts.extend([anvil_base, anvil_face, anvil_horn])

    # Graduated chrome ring mandrel (d=22 x 76 at x=+40, z=24)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("ring_mandrel", 22, 76), *CHROME), x=40, z=24))

    # Brass chasing hammer (120 x 24 x 24 at x=+20, y=-48, z=24)
    hammer_head = s3d.at(s3d.material(s3d.box("brass_hammer_head", 28, 24, 24), *BRASS), x=76, y=-48, z=24)
    hammer_handle = s3d.at(s3d.material(s3d.box("brass_hammer_handle", 120, 12, 12), *OAK), x=2, y=-48, z=24)
    parts.extend([hammer_head, hammer_handle])

    return s3d.assembly("hobby_jewelry_bench_anvil_pin", *parts)
