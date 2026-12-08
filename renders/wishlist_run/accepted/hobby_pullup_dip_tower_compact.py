"""Freestanding steel pull-up and dip power tower with forearm pads and foam bar."""
import sand3d as s3d

STEEL = ("steel", "#23262C")
LEATHER = ("leather", "#1E2024")
FOAM = ("foam", "#D42626")

W, D, H = 980, 920, 2120


def build():
    parts = []
    # H-base skids (980 x 920 footprint)
    for sx in (-440, 440):
        parts.append(s3d.at(s3d.material(s3d.box(f"base_skid_{sx}", 100, D, 60), *STEEL), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("base_crossbar", 780, 100, 60), *STEEL), z=0))

    # Twin vertical uprights (z = 60..2040)
    for sx in (-440, 440):
        parts.append(s3d.at(s3d.material(s3d.box(f"upright_{sx}", 100, 100, 1980), *STEEL), x=sx, z=60))

    # Top crossbeam (z = 2040..2120)
    parts.append(s3d.at(s3d.material(s3d.box("top_crossbeam", 980, 100, 80), *STEEL), z=2040))

    # Leather forearm pads + dip handles on inner upright faces
    for sx in (-440, 440):
        parts.append(s3d.at(s3d.material(s3d.box(f"forearm_pad_{sx}", 100, 260, 40), *LEATHER), x=sx, y=-120, z=1420))
        parts.append(s3d.at(s3d.material(s3d.box(f"dip_handle_{sx}", 40, 180, 40), *LEATHER), x=sx + (60 if sx > 0 else -60), y=60, z=1320))

    # High pull-up bar with red foam grip
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pullup_bar", 32, 780), *STEEL), x=-390, z=1980, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("foam_grip", 44, 560), *FOAM), x=-280, z=1980, ry=90))

    return s3d.assembly("hobby_pullup_dip_tower_compact", *parts)
