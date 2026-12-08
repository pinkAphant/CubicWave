"""Four-post whitewashed timber wedding chuppah with draped curtains and floral garlands."""
import sand3d as s3d

PINE = ("pine", "#EAE4DA")
FABRIC = ("fabric", "#F8F4EE")
LEAF = ("leaf", "#3E7844")
BLOSSOM = ("glossy_plastic", "#F2B8C6")


def build():
    parts = []
    for sx in (-1000, 1000):
        for sy in (-1000, 1000):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_base_{sx}_{sy}", 200, 200, 80), *PINE), x=sx, y=sy, z=0))
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 100, 100, 2200), *PINE), x=sx, y=sy, z=80))

    parts.append(s3d.at(s3d.material(s3d.box("beam_front", 2200, 100, 120), *PINE), y=-1000, z=2280))
    parts.append(s3d.at(s3d.material(s3d.box("beam_back", 2200, 100, 120), *PINE), y=1000, z=2280))
    parts.append(s3d.at(s3d.material(s3d.box("beam_left", 100, 2200, 120), *PINE), x=-1000, z=2280))
    parts.append(s3d.at(s3d.material(s3d.box("beam_right", 100, 2200, 120), *PINE), x=1000, z=2280))
    for i in range(5):
        parts.append(s3d.at(s3d.material(s3d.box(f"canopy_slat_{i}", 2200, 80, 40), *PINE), y=-800 + i * 400, z=2360))

    for sy in (-1000, 1000):
        parts.append(s3d.at(s3d.material(s3d.box(f"curtain_back_{sy}", 1900, 24, 1800), *FABRIC), y=sy, z=400))
    for sx in (-1000, 1000):
        parts.append(s3d.at(s3d.material(s3d.box(f"curtain_side_{sx}", 24, 1900, 1800), *FABRIC), x=sx, z=400))

    with s3d.facets(6):
        for sx in (-1000, 1000):
            for sy in (-1000, 1000):
                parts.append(s3d.at(s3d.material(s3d.sphere(f"garland_leaf_{sx}_{sy}", 220), *LEAF), x=sx, y=sy, z=2120))
                parts.append(s3d.at(s3d.material(s3d.sphere(f"garland_bloom_{sx}_{sy}", 120), *BLOSSOM), x=sx, y=sy, z=2240))

    return s3d.assembly("sd_wedding_arch_draped_four_post_chuppah", *parts)
