"""Plump pink ceramic piggy bank with snout, ears, four legs, and coin slot (160x115x135 mm)."""
import sand3d as s3d

PINK = ("ceramic", "#F49CB8")
DARK = ("ceramic", "#C96A88")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.sphere("pig_body", 118), *PINK), z=16))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pig_snout", 36, 22), *DARK), x=-54, z=68, ry=-90))
        for i, (lx, ly) in enumerate(((-30, -24), (-30, 24), (30, -24), (30, 24))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pig_leg_{i}", 24, 34), *PINK), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("ear_l", 22, 28, 0), *PINK), x=-32, y=-24, z=110))
        parts.append(s3d.at(s3d.material(s3d.cone("ear_r", 22, 28, 0), *PINK), x=-32, y=24, z=110))
    parts.append(s3d.at(s3d.material(s3d.box("coin_slot", 28, 5, 6), *DARK), z=128))
    return s3d.assembly("nightstand_piggy_bank_ceramic", *parts)
