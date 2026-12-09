"""Circular gold hoop wedding arch with sheer swags and rose clusters."""
import sand3d as s3d

GOLD = ("painted_metal", "#D4A84A")
FABRIC = ("fabric", "#F4F0EA")
LEAF = ("leaf", "#4E7838")
ROSE = ("painted_metal", "#C94C64")

WIDTH = 2300
DEPTH = 480
HEIGHT = 2400


def build():
    parts = []
    with s3d.facets(12):
        for side, sx in [("left", -1), ("right", 1)]:
            parts.append(s3d.at(s3d.material(s3d.box(f"weighted_foot_{side}", 220, DEPTH, 40), *GOLD), x=sx * 1040, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"foot_stem_{side}", 48, 220), *GOLD), x=sx * 1040, z=40))
        hoop = s3d.wire("gold_tubular_hoop", [(-1040, 0, 260), (-1040, 0, 1250), (-760, 0, 1900), (0, 0, 2140), (760, 0, 1900), (1040, 0, 1250), (1040, 0, 260)], 48)
        parts.append(s3d.material(hoop, *GOLD))
    for i, (x, z, w, h) in enumerate([(-650, 1780, 420, 180), (0, 2040, 520, 180), (650, 1780, 420, 180), (-920, 1250, 260, 360), (920, 1250, 260, 360)]):
        parts.append(s3d.at(s3d.material(s3d.box(f"sheer_swag_{i}", w, 24, h), *FABRIC), x=x, y=-30, z=z))
    for i, (x, y, z) in enumerate([(-920, -80, 1500), (-720, -100, 1850), (-420, -90, 2070), (0, -100, 2180), (420, -90, 2070), (720, -100, 1850), (920, -80, 1500), (-980, 0, 1100), (980, 0, 1100)]):
        parts.append(s3d.at(s3d.material(s3d.box(f"leaf_cluster_{i}", 180, 120, 120), *LEAF), x=x, y=y, z=z))
        parts.append(s3d.at(s3d.material(s3d.box(f"rose_cluster_{i}", 100, 100, 100), *ROSE), x=x, y=y - 70, z=z + 20))
    return s3d.assembly("sd_wedding_arch_floral_circular_hoop", *parts)
