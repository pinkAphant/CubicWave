"""Leaning staggered roadside stack of 6 mismatched chrome and rusted wheel covers (420x420x285 mm)."""
import sand3d as s3d

CHROME = ("chrome", "#C6CDD4")
RUST = ("steel", "#72442A")
GOLD = ("brass", "#B89042")


def build():
    parts = []
    offsets = [(0, 0), (14, -10), (26, 8), (38, -14), (48, 12), (58, -6)]
    mats = [CHROME, RUST, CHROME, GOLD, RUST, CHROME]
    with s3d.facets(22):
        for i, ((ox, oy), mat) in enumerate(zip(offsets, mats)):
            parts.append(s3d.at(s3d.material(s3d.cone(f"cover_{i}", 370, 48, d2=260), *mat), x=ox, y=oy, z=i * 44))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"center_{i}", 88, 18), *mat), x=ox, y=oy, z=i * 44 + 44))
    asm = s3d.assembly("hubcap_stack_leaning_staggered", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
