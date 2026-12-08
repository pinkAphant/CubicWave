"""Chaos rune altar with jagged slabs, spiked fence, rune plate, and horned skull."""
import sand3d as s3d

ROCK = ("rock", "#3B3238")
STEEL = ("steel", "#2E3238")
RUNE = ("light", "#FF3858")
BONE = ("ceramic", "#D8D0C2")

WIDTH = 1300
DEPTH = 1260
HEIGHT = 1540


def build():
    parts = []
    # Stepped jagged rock plinth seated at z=0
    plinth = s3d.at(s3d.material(s3d.box("altar_plinth", 1120, 1080, 220), *ROCK), z=0)
    slab_1 = s3d.at(s3d.material(s3d.box("altar_slab_1", 920, 880, 220), *ROCK), z=220)
    slab_2 = s3d.at(s3d.material(s3d.box("altar_slab_2", 720, 680, 200), *ROCK), z=440)
    parts.extend([plinth, slab_1, slab_2])

    # Jagged tilted rock slabs on sides
    for i, sx in enumerate((-1, 1)):
        slab = s3d.at(
            s3d.material(s3d.box(f"jagged_slab_{i}", 180, 420, 680), *ROCK),
            x=sx * 420,
            y=60,
            z=220,
            ry=sx * 14,
        )
        parts.append(slab)

    # Spiked steel perimeter fence posts
    with s3d.facets(6):
        for i, (px, py) in enumerate(((-520, -420), (520, -420), (-520, 420), (520, 420))):
            post = s3d.at(s3d.material(s3d.cylinder(f"fence_post_{i}", 64, 560), *STEEL), x=px, y=py, z=220)
            spike = s3d.at(s3d.material(s3d.cone(f"fence_spike_{i}", 72, 140, d2=0), *STEEL), x=px, y=py, z=780)
            parts.extend([post, spike])

    # Jagged chaos-arrow rune plate on front of slab_2
    rune_plate = s3d.at(s3d.material(s3d.box("chaos_rune_plate", 260, 24, 260), *RUNE), y=-346, z=420)
    rune_arrow = s3d.at(s3d.material(s3d.wedge("chaos_rune_arrow", 120, 32, 160), *RUNE), y=-352, z=480)
    parts.extend([rune_plate, rune_arrow])

    # Horned skull finial on top of slab_2 (z=640..1540)
    with s3d.facets(8):
        skull_base = s3d.at(s3d.material(s3d.cylinder("skull_pedestal", 220, 120), *ROCK), z=640)
        skull = s3d.at(s3d.material(s3d.sphere("skull_finial", 260), *BONE), z=760)
        jaw = s3d.at(s3d.material(s3d.box("skull_jaw", 140, 120, 90), *BONE), y=-60, z=740)
        parts.extend([skull_base, skull, jaw])

    with s3d.facets(4):
        for i, sx in enumerate((-1, 1)):
            horn = s3d.at(
                s3d.material(s3d.cone(f"skull_horn_{i}", 90, 320, d2=16), *BONE),
                x=sx * 110,
                z=860,
                ry=sx * 38,
            )
            parts.append(horn)

    return s3d.assembly("rune_altar_chaos_skull", *parts)
