"""Midnight navy and hot pink Art Deco corner pilaster."""
import sand3d as s3d

WIDTH = 550
HEIGHT = 2400
NAVY = ("painted_metal", "#1B2440")
PINK = ("painted_metal", "#FF4D8D")
TRIM = ("painted_metal", "#2E3B63")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("pilaster_plinth", 550, 550, 120), *NAVY))
    parts.append(s3d.at(s3d.material(s3d.box("pilaster_shaft", 430, 430, 2040), *NAVY), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("pilaster_pink_band", 460, 460, 120), *PINK), z=1100))
    for i, (x, y) in enumerate(((-150, -225), (0, -225), (150, -225), (-225, -150), (-225, 0), (-225, 150))):
        parts.append(s3d.at(s3d.material(s3d.box(f"flute_{i}", 36, 36, 1960), *TRIM), x=x, y=y, z=160))
    parts.append(s3d.at(s3d.material(s3d.box("pilaster_crown", 550, 550, 240), *PINK), z=2160))
    return s3d.assembly("vice_malibu_deco_pilaster", *parts)
