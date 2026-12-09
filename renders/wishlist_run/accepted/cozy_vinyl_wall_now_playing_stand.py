"""Walnut 'Now Playing' tabletop vinyl LP sleeve easel stand with brass wire back support."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3820")
BRASS = ("brass", "#D9AC3C")
FABRIC_BLUE = ("fabric", "#2A68C8")
FABRIC_GOLD = ("fabric", "#FFCA3A")


def build():
    parts = []
    # Walnut grooved base (220 x 110 x 24 at z=0)
    base = s3d.at(s3d.material(s3d.box("walnut_easel_base", 220, 110, 24), *WALNUT), z=0)
    parts.append(base)

    # Brass wire back support strut (z=24..280)
    with s3d.facets(8):
        strut = s3d.at(s3d.material(s3d.cylinder("brass_back_strut", 12, 256), *BRASS), y=42, z=24, rx=-12)
        parts.append(strut)

    # Colorful 12-inch album jacket leaning against strut (312 x 16 x 312 -> total Z=280)
    jacket = s3d.at(s3d.material(s3d.box("album_jacket_blue", 312, 16, 256), *FABRIC_BLUE), y=14, z=24, rx=-12)
    parts.append(jacket)

    # Gold fabric album cover art block
    art = s3d.at(s3d.material(s3d.box("album_cover_art_gold", 180, 10, 180), *FABRIC_GOLD), y=2, z=62, rx=-12)
    parts.append(art)

    return s3d.assembly("cozy_vinyl_wall_now_playing_stand", *parts)
