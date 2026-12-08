"""Circulating pet water fountain with daisy spout: 210x210x185 mm."""
import sand3d as s3d

WHITE = ("plastic", "#F4F4F0")
YELLOW = ("plastic", "#FFCA3A")
GREEN = ("plastic", "#42B883")
WATER = ("water", "#A8E6FA")
GLOW = ("light", "#38B6FF")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("basin", 210, 110), *WHITE))
        parts.append(s3d.at(s3d.material(s3d.cylinder("water_level", 186, 12), *WATER), z=96))
        parts.append(s3d.at(s3d.material(s3d.cylinder("flower_stem", 22, 55), *GREEN), z=110))
        parts.append(s3d.at(s3d.material(s3d.cylinder("flower_center", 44, 20), *YELLOW), z=165))
        for i in range(6):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"petal_{i}", 26, 12), *YELLOW),
                                x=38 * __import__("math").cos(i * 6.2832 / 6),
                                y=38 * __import__("math").sin(i * 6.2832 / 6), z=169))
    parts.append(s3d.at(s3d.material(s3d.box("level_window", 60, 12, 26), *GLOW), y=-102, z=40))
    return s3d.assembly("pet_water_fountain_flower", *parts)
