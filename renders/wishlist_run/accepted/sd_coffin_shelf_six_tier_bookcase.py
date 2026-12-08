"""Hexagonal coffin-shaped bookcase with five shelves."""
import sand3d as s3d

WALNUT = ("walnut", "#3A241A")
VELVET = ("velvet", "#7A1C24")

WIDTH = 680
DEPTH = 320
HEIGHT = 1880


def build():
    parts = []
    # Hollowed coffin outer frame seated at z=0
    outer = s3d.at(s3d.material(s3d.box("coffin_outer_frame", WIDTH, DEPTH, HEIGHT), *WALNUT), z=0)
    cavity = s3d.at(s3d.box("coffin_book_cavity", WIDTH - 60, DEPTH - 24, HEIGHT - 60), z=30)
    parts.append(s3d.cut(outer, cavity))

    # Crimson velvet back panel
    parts.append(s3d.at(s3d.material(s3d.box("velvet_back_panel", WIDTH - 60, 16, HEIGHT - 60), *VELVET), y=140, z=30))

    # Five interior horizontal shelves
    for i in range(5):
        sz = 300 + i * 280
        parts.append(s3d.at(s3d.material(s3d.box(f"interior_shelf_{i}", WIDTH - 60, DEPTH - 24, 24), *WALNUT), z=sz))

    return s3d.assembly("sd_coffin_shelf_six_tier_bookcase", *parts)
