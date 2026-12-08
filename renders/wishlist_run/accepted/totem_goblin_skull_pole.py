"""Goblin Skull War-Totem 680x540x2040 mm seated at z=0: crooked bark pole lashed with leather straps, cross-spear arms, and three impaled plastic skulls."""
import sand3d as s3d

BARK = ("bark", "#5A4028")
LEATHER = ("leather", "#4E301E")
BONE = ("plastic", "#DFD8C8")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("rock_base", 340, 90), *BARK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("main_pole", 110, 1950), *BARK), z=90))
        # leather lashings
        for i, lz in enumerate((420, 960, 1500)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"lash_{i}", 130, 40), *LEATHER), z=lz))
        # cross-spear arms
        parts.append(s3d.at(s3d.material(s3d.box("cross_arm", 680, 40, 40), *BARK), z=1300))
        # three impaled skulls: two on the cross arms, one crowning the pole
        for i, sx in enumerate((-290, 290)):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"skull_{i}", 120), *BONE), x=sx, z=1240))
        parts.append(s3d.at(s3d.material(s3d.sphere("skull_crown", 150), *BONE), z=1890))
    return s3d.assembly("totem_goblin_skull_pole", *parts)
