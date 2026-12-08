"""Shaman Feather-Staff Totem Rack 740x480x1780 mm seated at z=0: oak notched frame holding three bark ceremonial staves crowned with fabric feathers."""
import sand3d as s3d

OAK = ("oak", "#6B462A")
BARK = ("bark", "#5E4028")
FAB_R = ("fabric", "#E85838")
FAB_C = ("fabric", "#48C8E8")


def build():
    parts = []
    # Oak notched frame: two side posts + two cross rails
    for sx in (-320, 320):
        parts.append(s3d.at(s3d.material(s3d.box(f"frame_post_{sx}", 60, 60, 1120), *OAK), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("frame_rail_low", 700, 50, 60), *OAK), z=320))
    parts.append(s3d.at(s3d.material(s3d.box("frame_rail_high", 700, 50, 60), *OAK), z=980))

    # Three bark ceremonial staves crowned with fabric feathers
    for i, sx in enumerate((-200, 0, 200)):
        h = 1560 + i * 40
        parts.append(s3d.at(s3d.material(s3d.box(f"staff_{i}", 44, 44, h), *BARK), x=sx, z=0))
        mat = FAB_R if i % 2 == 0 else FAB_C
        parts.append(s3d.at(s3d.material(s3d.box(f"feather_{i}", 90, 24, 220), *mat), x=sx, z=h))
        parts.append(s3d.at(s3d.material(s3d.box(f"feather_w_{i}", 180, 20, 90), *mat), x=sx, z=h - 90))

    return s3d.assembly("totem_feather_staff_rack", *parts)
