"""Brass-framed glass heart ring box with velvet pad (130x120x75 mm)."""
import sand3d as s3d

BRASS = ("brass", "#C99A3B")
GLASS = ("glass", "#DCEEF4")
VELVET = ("velvet", "#F2C8D4")


def build():
    parts = []
    # Brass base plate
    parts.append(s3d.at(s3d.material(s3d.box("box_base", 130, 120, 10), *BRASS), z=0))
    # Four corner brass posts
    for i, (px, py) in enumerate(((-58, -54), (58, -54), (-58, 54), (58, 54))):
        parts.append(s3d.at(s3d.material(s3d.box(f"frame_post_{i}", 10, 10, 55), *BRASS), x=px, y=py, z=10))
    # Top brass rails
    parts.append(s3d.at(s3d.material(s3d.box("top_rail_f", 126, 10, 10), *BRASS), y=-54, z=65))
    parts.append(s3d.at(s3d.material(s3d.box("top_rail_b", 126, 10, 10), *BRASS), y=54, z=65))
    parts.append(s3d.at(s3d.material(s3d.box("top_rail_l", 10, 108, 10), *BRASS), x=-58, z=65))
    parts.append(s3d.at(s3d.material(s3d.box("top_rail_r", 10, 108, 10), *BRASS), x=58, z=65))
    # Clear glass heart panels (front, back, left, right)
    parts.append(s3d.at(s3d.material(s3d.box("glass_front", 106, 4, 55), *GLASS), y=-54, z=10))
    parts.append(s3d.at(s3d.material(s3d.box("glass_back", 106, 4, 55), *GLASS), y=54, z=10))
    parts.append(s3d.at(s3d.material(s3d.box("glass_left", 4, 98, 55), *GLASS), x=-58, z=10))
    parts.append(s3d.at(s3d.material(s3d.box("glass_right", 4, 98, 55), *GLASS), x=58, z=10))
    # Velvet ring pad inside
    parts.append(s3d.at(s3d.material(s3d.box("velvet_pad", 100, 90, 16), *VELVET), z=10))
    return s3d.assembly("sd_velvet_ring_box_heart_glass_trinket", *parts)
