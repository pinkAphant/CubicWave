"""Woven wicker festival picnic hamper with hinged lid and leather straps."""
import sand3d as s3d

WICKER = ("oak", "#B88A4E")
LEATHER = ("leather", "#5A3520")
CLOTH = ("fabric", "#C9342C")

WIDTH = 480
DEPTH = 340
HEIGHT = 280


def build():
    parts = []
    # Oak lattice hamper base (z=0..200)
    base_floor = s3d.at(s3d.material(s3d.box("hamper_floor", WIDTH, DEPTH, 24), *WICKER), z=0)
    parts.append(base_floor)

    for sx in (-1, 1):
        side_wall = s3d.at(s3d.material(s3d.box(f"hamper_side_{sx}", 24, DEPTH, 176), *WICKER), x=sx * (WIDTH // 2 - 12), z=24)
        parts.append(side_wall)
    for sy in (-1, 1):
        end_wall = s3d.at(s3d.material(s3d.box(f"hamper_end_{sy}", WIDTH - 48, 24, 176), *WICKER), y=sy * (DEPTH // 2 - 12), z=24)
        parts.append(end_wall)

    # Checkered cloth liner peeking inside
    liner = s3d.at(s3d.material(s3d.box("checkered_liner", WIDTH - 56, DEPTH - 56, 16), *CLOTH), z=180)
    parts.append(liner)

    # Leather side straps
    for sx in (-1, 1):
        strap = s3d.at(s3d.material(s3d.box(f"leather_strap_{sx}", 28, DEPTH + 8, 190), *LEATHER), x=sx * 140, z=10)
        parts.append(strap)

    # Hinged wicker lid (z=200..280)
    lid_panel = s3d.at(s3d.material(s3d.box("hamper_lid", WIDTH, DEPTH, 24), *WICKER), z=200)
    lid_rim = s3d.at(s3d.material(s3d.box("lid_rim", WIDTH - 48, DEPTH - 48, 56), *WICKER), z=224)
    lid_group = s3d.group("lid_hinge_group", lid_panel, lid_rim)
    s3d.joint("lid_hinge", lid_group, on=s3d.bbox(parts[2], "+Y+Z"), kind="revolute", axis="X", range=(0, 95))
    parts.append(lid_group)

    return s3d.assembly("wf_carnival_wicker_picnic_hamper", *parts)
