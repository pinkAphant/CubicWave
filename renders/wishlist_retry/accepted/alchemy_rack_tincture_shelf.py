"""Herbalist Tincture Counter Shelf 840x220x620 mm seated at z=0: two-tier pine step shelf holding ten amber dropper bottles and dried leaf bundles."""
import sand3d as s3d

PINE = ("pine", "#A87848")
AMBER = ("glass", "#A85C24")
LEAF = ("leaf", "#3E7834")


def build():
    parts = []
    # two-tier pine step shelf
    for sx in (-400, 400):
        parts.append(s3d.at(s3d.material(s3d.box(f"end_frame_{sx}", 40, 220, 620), *PINE), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("back_slat", 760, 20, 620), *PINE), y=100, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 760, 200, 24), *PINE), z=200))
    parts.append(s3d.at(s3d.material(s3d.box("upper_shelf", 760, 120, 24), *PINE), y=40, z=420))
    # ten amber dropper bottles across the two tiers
    with s3d.facets(8):
        for i in range(5):
            x = -300 + i * 150
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"bottle_low_{i}", 48, 120), *AMBER), x=x, y=-20, z=224))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"bottle_high_{i}", 48, 120), *AMBER), x=x, y=20, z=444))
        # dried leaf bundles resting on the upper shelf
        for i in range(5):
            x = -300 + i * 150
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"leaf_bundle_{i}", 40, 90), *LEAF), x=x, y=-40, z=444))
    return s3d.assembly("alchemy_rack_tincture_shelf", *parts)
