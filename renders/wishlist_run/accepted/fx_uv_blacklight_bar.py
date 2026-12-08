"""Club `steel` (#2c3036) 36-inch UV blacklight fixture seated at z=0 on end brackets with glowing `light` (#8838ff) fluorescent tube."""
import sand3d as s3d

STEEL = ("steel", "#2C3036")
UV = ("light", "#8838FF")


def build():
    parts = []
    for sx in (-440, 440):
        parts.append(s3d.at(s3d.material(s3d.box(f"end_bracket_{sx}", 80, 96, 110), *STEEL), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("housing", 800, 60, 40), *STEEL), z=70))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("uv_tube", 48, 800), *UV), x=-400, z=36, ry=90))
    return s3d.assembly("fx_uv_blacklight_bar", *parts)
