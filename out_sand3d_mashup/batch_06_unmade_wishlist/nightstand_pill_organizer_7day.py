"""Seven-compartment rainbow weekly pill organizer with snap lids (190x42x26 mm)."""
import sand3d as s3d

BASE = ("plastic", "#F4F4F0")
COLORS = [
    ("glass", "#FF595E"),
    ("glass", "#FF924C"),
    ("glass", "#FFCA3A"),
    ("glass", "#8AC926"),
    ("glass", "#1982C4"),
    ("glass", "#6A4C93"),
    ("glass", "#FF70A6"),
]


def build():
    parts = [s3d.chamfer(s3d.material(s3d.box("pill_tray", 190, 40, 20), *BASE), 3)]
    for i, mat in enumerate(COLORS):
        px = -78 + i * 26
        parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box(f"lid_{i}", 24, 38, 6), *mat), 1), x=px, z=20))
    return s3d.assembly("nightstand_pill_organizer_7day", *parts)
