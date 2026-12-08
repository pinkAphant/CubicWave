"""Obsidian Hexagonal Shield 600x150x720 mm seated at z=0: six-sided dark rock layered plate shield bound in copper corner brackets with magma crack lines."""
import sand3d as s3d

ROCK = ("rock", "#22242C")
COPPER = ("copper", "#C46E38")
MAGMA = ("light", "#FF4422")


def build():
    parts = []
    with s3d.facets(6):
        parts.append(s3d.at(s3d.material(s3d.cylinder("hex_backing", 600, 48), *ROCK), y=24, z=360, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hex_face_plate", 480, 32), *ROCK), y=-12, z=360, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hex_boss", 140, 48), *COPPER), y=-44, z=360, rx=90))
    # copper corner brackets at hex vertices
    for i, (bx, bz) in enumerate(((0, 660), (0, 60), (255, 510), (-255, 510), (255, 210), (-255, 210))):
        parts.append(s3d.at(s3d.material(s3d.box(f"bracket_{i}", 60, 60, 60), *COPPER), x=bx, y=-20, z=bz - 30))
    # magma crack lines radiating from the boss
    for i, (cx, cz, w, h) in enumerate(((0, 520, 24, 120), (0, 200, 24, 120), (150, 360, 120, 24), (-150, 360, 120, 24), (110, 470, 90, 20), (-110, 250, 90, 20))):
        parts.append(s3d.at(s3d.material(s3d.box(f"magma_crack_{i}", w, 12, h), *MAGMA), x=cx, y=-30, z=cz))
    return s3d.assembly("rpg_shield_obsidian_hex", *parts)
