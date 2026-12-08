"""Herbalist timber compost crib with soil, leaf clippings, and pitchfork."""
import sand3d as s3d

PINE = ("pine", "#8E6840")
SOIL = ("soil", "#3E2E22")
LEAF = ("leaf", "#4A8A3E")
STEEL = ("steel", "#586068")
WOOD = ("oak", "#7A5230")


def build():
    parts = []
    # Slatted pine square bin (920 x 920 x 620)
    for sx in (-440, 440):
        for sy in (-440, 440):
            parts.append(s3d.at(s3d.material(s3d.box(f"corner_{sx}_{sy}", 40, 40, 620), *PINE), x=sx, y=sy, z=0))
    for sz in (120, 320, 520):
        parts.append(s3d.at(s3d.material(s3d.box(f"slat_f_{sz}", 920, 24, 110), *PINE), y=-448, z=sz))
        parts.append(s3d.at(s3d.material(s3d.box(f"slat_b_{sz}", 920, 24, 110), *PINE), y=448, z=sz))
        parts.append(s3d.at(s3d.material(s3d.box(f"slat_l_{sz}", 24, 860, 110), *PINE), x=-448, z=sz))
        parts.append(s3d.at(s3d.material(s3d.box(f"slat_r_{sz}", 24, 860, 110), *PINE), x=448, z=sz))

    # Rich dark soil bed and heaped leaf clippings
    parts.append(s3d.at(s3d.material(s3d.box("soil_bed", 860, 860, 480), *SOIL), z=20))
    with s3d.facets(6):
        for i, (lx, ly, lz) in enumerate([(-180, -140, 520), (160, 120, 540), (0, 0, 580), (-140, 160, 510), (180, -160, 520)]):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"leaf_heap_{i}", 220), *LEAF), x=lx, y=ly, z=lz))

    # Resting pitchfork
    parts.append(s3d.at(s3d.material(s3d.box("fork_handle", 32, 32, 720), *WOOD), x=260, y=-220, z=180, rx=-24))
    parts.append(s3d.at(s3d.material(s3d.box("fork_head", 140, 20, 160), *STEEL), x=260, y=-360, z=740, rx=-24))
    for tx in (-50, 0, 50):
        parts.append(s3d.at(s3d.material(s3d.box(f"fork_tine_{tx}", 16, 16, 120), *STEEL), x=260 + tx, y=-380, z=640, rx=-24))

    return s3d.assembly("druid_herbal_compost_crib", *parts)
