"""Stylized low-poly trophy case (hall of fame plaque) seated at z=0."""
import sand3d as s3d

MARBLE = ("marble", "#DCD8D0")
BRASS = ("brass", "#C89838")
GLASS = ("glass", "#DFF2F8")
STEEL = ("steel", "#23262C")


def build():
    parts = []
    # Angled wall-style floor stand tiled with 12 raised brass inductee plates
    parts.append(s3d.at(s3d.material(s3d.box("plaque_stand", 1450, 520, 120), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("plaque_back", 1450, 60, 1830), *MARBLE), y=230, z=120))
    for px in (-480, -160, 160, 480):
        for pz in (420, 820, 1220, 1620):
            parts.append(s3d.at(s3d.material(s3d.box(f"plate_{px}_{pz}", 260, 24, 180), *BRASS), x=px, y=190, z=pz))
    return s3d.assembly("ev_trophy_case_hall_of_fame_plaque", *parts)
