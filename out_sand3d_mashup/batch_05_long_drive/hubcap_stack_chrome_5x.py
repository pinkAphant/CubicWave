"""Neat vertical stack of 5 domed vintage chrome dog-dish steel-wheel hubcaps (290x290x215 mm)."""
import sand3d as s3d

CHROME = ("chrome", "#CFD6DC")
RUST = ("steel", "#704228")


def build():
    parts = []
    with s3d.facets(22):
        for i in range(5):
            mat = CHROME if i != 2 else RUST
            parts.append(s3d.at(s3d.material(s3d.cone(f"cap_{i}", 285, 52, d2=185), *mat), z=i * 38))
            parts.append(s3d.at(s3d.material(s3d.torus(f"lip_{i}", 285, 10), *mat), z=i * 38))
    asm = s3d.assembly("hubcap_stack_chrome_5x", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
