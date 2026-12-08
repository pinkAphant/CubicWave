"""Three-tier stacking vermicompost worm farm bin with spigot."""
import sand3d as s3d

DARK = ("plastic", "#23262C")
TRAY = ("plastic", "#2E5B4E")
BRASS = ("brass", "#D9AC3C")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            for sy in (-1, 1):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"leg_{sx}_{sy}", 36, 120), *DARK), x=sx * 170, y=sy * 170, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tap_pipe", 24, 60), *BRASS), x=0, y=-190, z=100, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tap_valve", 36, 20), *BRASS), x=0, y=-210, z=100, rx=90))
        for i in range(3):
            z0 = 120 + i * 160
            parts.append(s3d.at(s3d.material(s3d.box(f"tray_{i}", 440, 440, 150), *TRAY), z=z0))
        parts.append(s3d.at(s3d.material(s3d.box("lid", 440, 440, 30), *DARK), z=600))
    return s3d.assembly("pet_worm_composter_3tier", *parts)
