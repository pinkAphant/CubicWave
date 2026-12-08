"""Copper gravy warmer with brass tripod stand and tea-light glow."""
import sand3d as s3d

COPPER = ("copper", "#C46D3B")
BRASS = ("brass", "#C99A3B")
FLAME = ("light", "#FF9828")


def build():
    parts = []
    with s3d.facets(10):
        for i, (lx, ly) in enumerate(((-95, -50), (95, -50), (0, 70))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tripod_leg_{i}", 14, 100), *BRASS), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tea_light_cup", 64, 24), *BRASS), z=96))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tea_light_flame", 24, 24), *FLAME), z=116))
        parts.append(s3d.at(s3d.material(s3d.cylinder("boat_cradle_ring", 110, 16), *BRASS), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("gravy_boat_body", 104, 44), *COPPER), z=136))
        parts.append(s3d.at(s3d.material(s3d.cone("gravy_boat_spout", 44, 40, d2=16), *COPPER), x=52, z=158, ry=90))
    return s3d.assembly("sd_gravy_boat_copper_warmer_stand", *parts)
