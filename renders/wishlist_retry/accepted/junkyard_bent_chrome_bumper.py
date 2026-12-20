"""Twisted 1950s chrome car bumper with one bent corner."""
import sand3d as s3d

CHROME = ("chrome", "#b8c0c6")
RUST = ("steel", "#704228")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("bumper_main_bar", 60, 1720), *CHROME), x=-860, y=-100, z=110, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bumper_return_left", 60, 220), *CHROME), x=-860, y=-100, z=110, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bumper_bent_corner", 60, 220), *CHROME), x=860, y=-100, z=110, rx=90, rz=35))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bumperette_left", 44, 180), *CHROME), x=-600, y=-100, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bumperette_right", 44, 180), *CHROME), x=600, y=-100, z=0))
        parts.append(s3d.at(s3d.material(s3d.sphere("rust_blotch_1", 70), *RUST), x=-420, y=-125, z=80))
        parts.append(s3d.at(s3d.material(s3d.sphere("rust_blotch_2", 60), *RUST), x=520, y=-125, z=90))
    return s3d.assembly("junkyard_bent_chrome_bumper", *parts)
