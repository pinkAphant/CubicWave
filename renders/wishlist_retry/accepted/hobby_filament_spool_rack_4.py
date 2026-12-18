"""Desktop rack holding four 1 kg 3D-printer filament spools."""
import sand3d as s3d

STEEL = ("steel", "#282C32")
ALU = ("aluminium", "#C8D0D8")
SPOOL_MATS = [
    ("plastic", "#FF595E"),
    ("plastic", "#2A68C8"),
    ("plastic", "#42D498"),
    ("plastic", "#FFCA3A"),
]


def build():
    parts = []
    # Two side frames (x=+-184, 12 mm thick -> total X = 380 mm)
    for side, sx in [("left", -184), ("right", 184)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"frame_foot_{side}", 12, 220, 16), *STEEL), x=sx, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"frame_upright_{side}", 12, 24, 224), *STEEL), x=sx, z=16))

    # Dual horizontal aluminium rods (z=110 and z=220)
    for rname, rz in [("lower", 110), ("upper", 220)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"support_rod_{rname}", 356, 16, 16), *ALU), y=0, z=rz - 8))

    # Four filament spools (d=110, w=56)
    for i, (mat, hexcol) in enumerate(SPOOL_MATS):
        sx_pos = -126 + i * 84
        with s3d.facets(8):
            spool = s3d.at(
                s3d.material(s3d.cylinder(f"filament_spool_{i}", 110, 56), mat, hexcol),
                x=sx_pos - 28, y=0, z=118, ry=90,
            )
            parts.append(spool)

    return s3d.assembly("hobby_filament_spool_rack_4", *parts)
