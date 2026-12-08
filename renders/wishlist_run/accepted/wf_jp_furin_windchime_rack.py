"""Wooden archway rack hung with 12 glass furin wind chimes seated at z=0."""
import sand3d as s3d

PINE = ("pine", "#B88F58")
GLASS = ("glass", "#E2F4F8")
PAPER = ("fabric", "#F4F2EC")


def build():
    parts = []
    # Archway rack frame (1250 x 420 x 1650)
    for sx in (-600, 600):
        parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}", 50, 50, 1600), *PINE), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("crossbar", 1250, 50, 50), *PINE), z=1600))

    with s3d.facets(8):
        for i in range(12):
            cx = -520 + i * 95
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"chime_{i}", 48, 110), *GLASS), x=cx, z=1380))
            parts.append(s3d.at(s3d.material(s3d.box(f"strip_{i}", 24, 4, 140), *PAPER), x=cx, z=1240))

    return s3d.assembly("wf_jp_furin_windchime_rack", *parts)
