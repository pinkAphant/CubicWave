"""Standing winter lantern with frosted glowing glass and icicle trim (150x150x280 mm)."""
import sand3d as s3d

STEEL = ("steel", "#262A30")
GLOW = ("light", "#DCEEFF")
ICE = ("glass", "#C8ECFF")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("lantern_base", 140, 140, 24), *STEEL), 3),
        s3d.at(s3d.material(s3d.box("lantern_cap", 148, 148, 22), *STEEL), z=210),
        s3d.at(s3d.material(s3d.box("glow_core", 96, 96, 175), *GLOW), z=24),
    ]
    for cx, cy in ((-54, -54), (54, -54), (-54, 54), (54, 54)):
        parts.append(s3d.at(s3d.material(s3d.box(f"post_{cx}_{cy}", 14, 14, 188), *STEEL), x=cx, y=cy, z=24))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("roof_cone", 130, 48, 24), *STEEL), z=232))
        for i, ix in enumerate((-42, 0, 42)):
            parts.append(s3d.at(s3d.material(s3d.cone(f"icicle_{i}", 16, 42, 0), *ICE), x=ix, y=-66, z=210, rx=180))
    return s3d.assembly("xmas_icicle_lantern_hanging", *parts)
