"""Copper gravy warmer with brass tripod stand and tea-light glow."""
import sand3d as s3d

COPPER = ("copper", "#C46D3B")
BRASS = ("brass", "#C99A3B")
FLAME = ("light", "#FF9828")

WIDTH = 240
DEPTH = 150
HEIGHT = 180


def build():
    parts = []
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-85, -45), (85, -45), (0, 65))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tripod_leg_{i}", 18, 108), *BRASS), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tripod_ring", 190, 14), *BRASS), z=100))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tea_light_cup", 62, 32), *BRASS), z=114))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tea_light_flame", 28, 24), *FLAME), z=146))

    with s3d.facets(10):
        boat_outer = s3d.at(s3d.material(s3d.cylinder("gravy_boat", 120, 58), *COPPER), x=-20, z=122)
        boat_cut = s3d.at(s3d.cylinder("gravy_boat_cut", 96, 48), x=-20, z=136)
        boat = s3d.cut(boat_outer, boat_cut)
        parts.append(boat)
        parts.append(s3d.at(s3d.material(s3d.cylinder("pouring_spout", 24, 48), *COPPER), x=42, z=152, ry=65))

    return s3d.assembly("sd_gravy_boat_copper_warmer_stand", *parts)
