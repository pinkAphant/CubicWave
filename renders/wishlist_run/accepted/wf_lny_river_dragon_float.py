"""Wheeled river dragon parade float seated at z=0."""
import sand3d as s3d

CHASSIS = ("painted_metal", "#B81D1D")
RUBBER = ("rubber", "#22252A")
BRASS = ("brass", "#D6A84A")
STEEL = ("steel", "#343A40")


def build():
    parts = []
    with s3d.facets(10):
        for sx in (-1, 1):
            for sy in (-1, 1):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"tire_{sx}_{sy}", 420, 180), *RUBBER), x=sx * 920, y=440 if sy > 0 else -620, z=210, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("chassis", 2800, 1100, 220), *CHASSIS), z=220))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("dragon_hull", 760, 1600), *BRASS), x=-800, z=820, ry=90))
        parts.append(s3d.at(s3d.material(s3d.sphere("dragon_head", 560), *BRASS), x=920, z=920))
        parts.append(s3d.at(s3d.material(s3d.cone("dragon_snout", 360, 420, d2=120), *BRASS), x=1180, z=1020, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cone("dragon_tail", 520, 900, d2=60), *BRASS), x=-800, z=820, ry=-90))
    for i, sx in enumerate((-1, 1)):
        parts.append(s3d.at(s3d.material(s3d.box(f"wing_{i}", 900, 60, 620), *BRASS), x=sx * 200, y=sx * 420, z=920, rx=sx * 20))
    return s3d.assembly("wf_lny_river_dragon_float", *parts)
