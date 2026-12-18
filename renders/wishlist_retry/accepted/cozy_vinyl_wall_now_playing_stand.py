"""Walnut 'Now Playing' tabletop vinyl LP sleeve easel stand with album jacket."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3820")
BRASS = ("brass", "#D9AC3C")
BLUE = ("fabric", "#2A68C8")
YELLOW = ("fabric", "#FFCA3A")


def build():
    parts = []
    # Walnut grooved base (220 x 110 x 24)
    base = s3d.at(s3d.material(s3d.box("easel_base", 220, 110, 24), *WALNUT), z=0)
    parts.append(base)

    # Brass wire back support strut
    strut = s3d.at(s3d.material(s3d.box("brass_back_strut", 16, 16, 256), *BRASS), y=42, z=24)
    parts.append(strut)

    # Colorful 12-inch album jacket (280 x 12 x 280) leaning against strut
    album = s3d.at(s3d.material(s3d.box("album_jacket", 280, 12, 280), *BLUE), y=18, z=24, rx=-8)
    parts.append(album)

    # Yellow album cover art block
    art = s3d.at(s3d.material(s3d.box("album_art_yellow", 160, 8, 160), *YELLOW), y=8, z=84, rx=-8)
    parts.append(art)

    return s3d.assembly("cozy_vinyl_wall_now_playing_stand", *parts)
