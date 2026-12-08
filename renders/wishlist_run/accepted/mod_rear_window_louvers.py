"""1240x960x180 mm 1980s fastback rear-window louver slats seated at z=0: stepped ladder of seven
`plastic` (#222428) matte black sunshade slats on twin side rails (`s3d.facets(8)`)."""
import sand3d as s3d

SLAT = ("plastic", "#222428")
RAIL = ("plastic", "#1B1E22")


def build():
    parts = []
    for sx in (-600, 600):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"louver_rail_{sx}", 40, 960, 180), x=sx, z=0), *RAIL))
    for i in range(7):
        z = 20 + i * 22
        parts.append(s3d.material(
            s3d.at(s3d.box(f"louver_slat_{i}", 1160, 900, 14), z=z), *SLAT))
    return s3d.assembly("mod_rear_window_louvers", *parts)
