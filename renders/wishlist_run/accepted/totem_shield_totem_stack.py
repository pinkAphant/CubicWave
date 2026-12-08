"""Stacked War-Shield Totem 680x520x1920 mm seated at z=0: oak central post mounting three
overlapping painted-metal tribal shields and a top spearhead."""
import sand3d as s3d

OAK = ("oak", "#6E482C")
RED = ("painted_metal", "#B82828")
GOLD = ("painted_metal", "#E8B438")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("totem_base", 520, 120), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("totem_post", 180, 1620), *OAK), z=120))
        parts.append(s3d.at(s3d.material(s3d.cone("spearhead", 120, 220, d2=0), *GOLD), z=1700))
    # three overlapping shields: two flanking low, one central high
    for i, (sx, sz, mat) in enumerate(((-170, 560, RED), (170, 560, GOLD), (0, 900, RED))):
        parts.append(s3d.at(s3d.material(s3d.box(f"shield_{i}", 340, 40, 420), *mat),
                            x=sx, y=-120, z=sz))
    return s3d.assembly("totem_shield_totem_stack", *parts)
