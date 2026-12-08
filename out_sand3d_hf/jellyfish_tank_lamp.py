"""Faceted LED jellyfish mood tank, 110 x 110 x 295 mm."""
import sand3d as s3d

DARK = ("plastic", "#282B32")
WATER = ("water", "#2268A8")
CYAN = ("light", "#5CE6FF")


def build():
    parts = []
    with s3d.facets(22):
        parts.append(s3d.material(s3d.at(s3d.cylinder("tank_base", 110, 22), z=0), *DARK))
        parts.append(s3d.material(s3d.at(s3d.cylinder("tank_lid", 110, 22), z=273), *DARK))
    with s3d.facets(8):
        parts.append(s3d.material(s3d.at(s3d.tube("water_column", 94, 74, 251), z=22), *WATER))
    with s3d.facets(4):
        for i, (x, y, z) in enumerate([(-20, -12, 190), (20, 12, 126), (-8, 18, 63)]):
            parts.append(s3d.material(s3d.at(s3d.dome(f"jellyfish_dome_{i}", 34, 18), x=x, y=y, z=z), *CYAN))
            for j, dx in enumerate((-10, 10)):
                parts.append(s3d.material(s3d.wire(
                    f"jellyfish_tentacle_{i}_{j}",
                    [(x + dx, y, z + 2), (x + dx - 3, y, z - 12), (x + dx + 2, y, z - 25)], 10), *CYAN))
    return s3d.assembly("jellyfish_tank_lamp", *parts)
