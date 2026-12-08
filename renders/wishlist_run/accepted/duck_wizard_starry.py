"""Wizard rubber ducky with tall conical starry hat (94x110x128 mm)."""
import sand3d as s3d

YELLOW = ("rubber", "#F5D028")
ORANGE = ("rubber", "#F28C28")
VELVET = ("velvet", "#2D3E8C")
BRASS = ("brass", "#E8C44C")
BLACK = ("plastic", "#1E2025")


def build():
    parts = []
    with s3d.facets(8):
        body = s3d.at(s3d.material(s3d.sphere("duck_body", 76), *YELLOW), x=0, y=6, z=0)
        head = s3d.at(s3d.material(s3d.sphere("duck_head", 52), *YELLOW), x=0, y=-16, z=52)
        parts.extend([body, head])
        for i, sx in enumerate((-1, 1)):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"eye_{i}", 8), *BLACK), x=sx * 12, y=-38, z=76))
        parts.append(s3d.at(s3d.material(s3d.cone("beak", 20, 18, d2=8), *ORANGE), x=0, y=-40, z=62, rx=90))
        # Tall conical wizard hat seated on head
        parts.append(s3d.at(s3d.material(s3d.cylinder("hat_brim", 76, 10), *VELVET), x=0, y=-14, z=92))
        parts.append(s3d.at(s3d.material(s3d.cone("hat_cone", 56, 42, d2=6), *VELVET), x=0, y=-14, z=100))
        # Brass star badges on hat
        parts.append(s3d.at(s3d.material(s3d.box("star_badge_1", 12, 12, 12), *BRASS), x=0, y=-38, z=108))
        parts.append(s3d.at(s3d.material(s3d.box("star_badge_2", 10, 10, 10), *BRASS), x=-18, y=-30, z=104))
        parts.append(s3d.at(s3d.material(s3d.box("star_badge_3", 10, 10, 10), *BRASS), x=18, y=-30, z=104))
    return s3d.assembly("duck_wizard_starry", *parts)
