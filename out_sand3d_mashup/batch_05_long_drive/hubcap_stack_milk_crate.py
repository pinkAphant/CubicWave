"""Weathered plastic milk crate stuffed with 4 upright salvaged chrome hubcaps (360x360x410 mm)."""
import sand3d as s3d

CRATE_RED = ("plastic", "#9E2E26")
CHROME = ("chrome", "#CFD6DC")
RUST = ("steel", "#72452B")


def build():
    parts = []
    outer = s3d.material(s3d.box("crate_outer", 355, 355, 290), *CRATE_RED)
    parts.append(s3d.cut(outer, s3d.at(s3d.box("crate_in", 315, 315, 275), z=20)))
    with s3d.facets(20):
        for idx, (oy, mat) in enumerate(((-95, CHROME), (-30, RUST), (35, CHROME), (100, CHROME))):
            parts.append(s3d.at(s3d.material(s3d.cone(f"cap_{idx}", 310, 42, d2=200), *mat), y=oy, z=215, rx=90))
    asm = s3d.assembly("hubcap_stack_milk_crate", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
