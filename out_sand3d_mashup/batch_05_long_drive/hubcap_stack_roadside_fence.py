"""Weathered timber roadside hubcap display rack nailed with 4 salvaged hubcaps (1450x420x1180 mm)."""
import sand3d as s3d

PINE = ("pine", "#8A6D4A")
CHROME = ("chrome", "#CFD6DC")
RUST = ("steel", "#704228")


def build():
    parts = []
    for sx in (-560, 560):
        parts.append(s3d.at(s3d.material(s3d.box(f"foot_{sx}", 90, 420, 48), *PINE), x=sx, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}", 82, 82, 1140), *PINE), x=sx, z=48))
    for rz in (420, 880):
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_{rz}", 1450, 32, 125), *PINE), y=-45, z=rz))
    with s3d.facets(20):
        for idx, (hx, hz, mat) in enumerate(((-360, 940, CHROME), (360, 940, RUST), (-360, 480, RUST), (360, 480, CHROME))):
            parts.append(s3d.at(s3d.material(s3d.cone(f"cap_{idx}", 350, 46, d2=220), *mat), x=hx, y=-62, z=hz, rx=90))
    asm = s3d.assembly("hubcap_stack_roadside_fence", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
