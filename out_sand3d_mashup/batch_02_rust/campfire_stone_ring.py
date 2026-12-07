"""Classic Rust stone-ring survival campfire with crossed timber logs and embers 940x940x440 mm."""
import sand3d as s3d

STONE = ("rock", "#6E6D6A")
LOG = ("bark", "#5E432B")
EMBER = ("light", "#FF641A")
ASH = ("soil", "#36322E")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("ash_bed", 760, 48), *ASH), z=0))
        for ang in range(0, 360, 36):
            parts.append(s3d.at(s3d.material(s3d.box(f"rock_{ang}", 180, 140, 160), *STONE), y=-380, z=0, rz=ang))
        for ang in (0, 60, 120):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"log_{ang}", 95, 580), *LOG), x=-240, z=110, ry=78, rz=ang))
        parts.append(s3d.at(s3d.material(s3d.cone("fire_glow", 360, 340, d2=40), *EMBER), z=70))
    return s3d.assembly("campfire_stone_ring", *parts)
