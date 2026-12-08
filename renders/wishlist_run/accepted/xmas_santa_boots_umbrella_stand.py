"""Glazed ceramic Santa boot floor caddy with brass buckle and snow fur cuff."""
import sand3d as s3d

CERAMIC = ("ceramic", "#1E2226")
BRASS = ("brass", "#D4A843")
SNOW = ("snow", "#FAF7F2")

WIDTH = 260
DEPTH = 290
HEIGHT = 440


def build():
    parts = []
    with s3d.facets(8):
        # Sculpted glossy ceramic boot (260 x 290 x 440)
        sole = s3d.at(
            s3d.material(s3d.box("boot_sole", WIDTH, DEPTH, 36), *CERAMIC),
            y=-25,
            z=0,
        )
        toe = s3d.at(
            s3d.material(s3d.box("boot_toe", 220, 180, 110), *CERAMIC),
            y=-55,
            z=36,
        )
        shaft = s3d.at(
            s3d.material(s3d.box("boot_shaft", 220, 180, 294), *CERAMIC),
            y=35,
            z=36,
        )
        cuff = s3d.at(
            s3d.material(s3d.box("snow_fur_cuff", 240, 200, 110), *SNOW),
            y=35,
            z=330,
        )
        buckle = s3d.at(
            s3d.material(s3d.box("brass_buckle_strap", 232, 192, 36), *BRASS),
            y=35,
            z=220,
        )
        parts.extend([sole, toe, shaft, cuff, buckle])

    return s3d.assembly("xmas_santa_boots_umbrella_stand", *parts)
