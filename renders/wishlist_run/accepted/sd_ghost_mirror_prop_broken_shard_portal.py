"""Cracked dimensional portal mirror with jagged radial glass shards and violet glow."""
import sand3d as s3d

WIDTH = 920
DEPTH = 260
HEIGHT = 1860

ROCK_MAT = ('rock', '#4A4D50')
SHARD_MAT = ('glass', '#A8DCE8')
GLOW_MAT = ('light', '#8E3BFF')


def build():
    parts = []
    # Carved stone arch base seated at z=0
    base_plinth = s3d.at(s3d.material(s3d.box('portal_stone_plinth', WIDTH, DEPTH, 140), *ROCK_MAT), z=0)
    pier_l = s3d.at(s3d.material(s3d.box('portal_pier_left', 160, 220, 1520), *ROCK_MAT), x=-380, z=140)
    pier_r = s3d.at(s3d.material(s3d.box('portal_pier_right', 160, 220, 1520), *ROCK_MAT), x=380, z=140)
    lintel = s3d.at(s3d.material(s3d.box('portal_lintel', WIDTH, 220, 200), *ROCK_MAT), z=1660)
    parts.extend([base_plinth, pier_l, pier_r, lintel])

    # Violet glow backing panel
    glow_back = s3d.at(s3d.material(s3d.box('violet_glow_backing', 600, 24, 1520), *GLOW_MAT), z=140)
    parts.append(glow_back)

    # Jagged radial glass mirror shards (>=10 mm thick)
    with s3d.facets(6):
        shard_specs = [
            (-140, 180, 220, 680, -12),
            (140, 220, 220, 740, 14),
            (0, 420, 280, 820, 0),
            (-180, 780, 180, 520, -18),
            (180, 820, 180, 540, 18),
            (0, 960, 240, 560, 0),
        ]
        for idx, (sx, sz, sw, sh, skew) in enumerate(shard_specs, 1):
            shard = s3d.at(
                s3d.material(s3d.box(f'mirror_shard_{idx}', sw, 24, sh), *SHARD_MAT),
                x=sx, y=-36, z=sz, ry=skew,
            )
            parts.append(shard)

    return s3d.assembly('sd_ghost_mirror_prop_broken_shard_portal', *parts)
