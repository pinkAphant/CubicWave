"""Adamantite Ore Outcrop 980x920x840 mm seated at z=0: angular `rock` (#5a5e64) stone mound embedded with deep forest-green `painted_metal` (#347848) angular ore seams (`s3d.facets(6)`)."""
import sand3d as s3d

ROCK = ("rock", "#5A5E64")
ORE = ("painted_metal", "#347848")


def build():
    parts = []
    with s3d.facets(6):
        parts.append(s3d.at(s3d.material(s3d.cone("outcrop_mound", 980, 520, d2=320), *ROCK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("outcrop_peak", 420, 320, d2=60), *ROCK), x=-60, z=520))
    # embedded angular ore seams
    for i, (ox, oy, oz, rx, ry) in enumerate(((-180, -120, 220, 18, -22), (160, -100, 260, 14, 24), (0, 140, 300, -20, 8), (40, -40, 480, 6, -10))):
        parts.append(s3d.at(s3d.material(s3d.box(f"ore_seam_{i}", 120, 120, 220), *ORE), x=ox, y=oy, z=oz, rx=rx, ry=ry))
    return s3d.assembly("crystal_node_adamant_outcrop", *parts)
