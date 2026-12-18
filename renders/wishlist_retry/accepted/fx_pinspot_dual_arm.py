"""Dual-barrel `painted_metal` (#22252a) mirror-ball pinspot projector seated at z=0 with `light` (#e8f4ff) narrow-beam lenses."""
import sand3d as s3d

BODY = ("painted_metal", "#22252A")
LENS = ("light", "#E8F4FF")
TRIM = ("chrome", "#C8D0D8")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_plate", 240, 140, 24), *BODY), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("center_post", 48, 48, 110), *BODY), z=24))
    parts.append(s3d.at(s3d.material(s3d.box("cross_bar", 220, 44, 44), *BODY), z=134))
    with s3d.facets(8):
        for sx in (-76, 76):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"lens_{sx}", 56, 48), *LENS), x=sx, z=156))
    return s3d.assembly("fx_pinspot_dual_arm", *parts)
