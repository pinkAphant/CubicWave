"""Octagonal cemetery rotunda shrine with fluted columns, dome, and brass brazier."""
import sand3d as s3d

ROCK = ("rock", "#6B6D70")
BRASS = ("brass", "#B88A38")
FLAME = ("light", "#FF9A2E")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("dais_step_1", 1500, 120), *ROCK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("dais_step_2", 1320, 120), *ROCK), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("dais_top", 1160, 100), *ROCK), z=240))

    with s3d.facets(8):
        for i in range(6):
            import math
            ang = i * 60
            rad = 480
            cx = int(round(rad * math.cos(math.radians(ang))))
            cy = int(round(rad * math.sin(math.radians(ang))))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"column_{i}", 110, 1180), *ROCK), x=cx, y=cy, z=340))

    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.dome("rotunda_dome", 1360, 620), *ROCK), z=1520))
        parts.append(s3d.at(s3d.material(s3d.cylinder("brazier_stem", 120, 480), *BRASS), z=340))
        parts.append(s3d.at(s3d.material(s3d.cone("brazier_bowl", 260, 180, d2=380), *BRASS), z=820))
        parts.append(s3d.at(s3d.material(s3d.cone("eternal_flame", 140, 220, d2=20), *FLAME), z=1000))

    return s3d.assembly("sd_crypt_mausoleum_domed_rotunda_shrine", *parts)
