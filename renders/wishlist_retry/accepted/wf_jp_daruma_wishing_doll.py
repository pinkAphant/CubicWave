"""Weighted round red Daruma wishing doll seated at z=0."""
import sand3d as s3d

RED = ("painted_metal", "#C91D1D")
GOLD = ("painted_metal", "#E8C048")
WHITE = ("painted_metal", "#F4F0E6")


def build():
    with s3d.facets(12):
        body = s3d.at(s3d.material(s3d.sphere("daruma_body", 340), *RED), z=0)
    parts = [body]
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"brow_{sx}", 60, 12, 14), *GOLD), x=sx * 55, y=-150, z=200))
        with s3d.facets(8):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"eye_{sx}", 60, 12), *WHITE), x=sx * 55, y=-150, z=130, rx=90))
    return s3d.assembly("wf_jp_daruma_wishing_doll", *parts)
