"""Handled `pine` (#a87e50) wooden caddy seated at z=0 holding four `glass` (#c43228) and `glass` (#48a848) hot-sauce bottles."""
import sand3d as s3d

PINE = ("pine", "#A87E50")
RED = ("glass", "#C43228")
GREEN = ("glass", "#48A848")
CAP = ("plastic", "#222226")


def build():
    parts = []
    # Open-top wooden caddy with side handle cutouts
    base = s3d.at(s3d.material(s3d.box("caddy_base", 210, 140, 16), *PINE), z=0)
    front = s3d.at(s3d.material(s3d.box("caddy_front", 210, 16, 104), *PINE), y=-62, z=16)
    back = s3d.at(s3d.material(s3d.box("caddy_back", 210, 16, 104), *PINE), y=62, z=16)
    left = s3d.at(s3d.material(s3d.box("caddy_left", 16, 108, 104), *PINE), x=-97, z=16)
    right = s3d.at(s3d.material(s3d.box("caddy_right", 16, 108, 104), *PINE), x=97, z=16)
    parts.extend([base, front, back, left, right])

    # Four hot-sauce bottles seated on base
    with s3d.facets(8):
        for i, (bx, mat) in enumerate(((-66, RED), (-22, GREEN), (22, RED), (66, GREEN))):
            bottle = s3d.at(s3d.material(s3d.cylinder(f"sauce_bottle_{i}", 34, 110), *mat), x=bx, z=16)
            cap = s3d.at(s3d.material(s3d.cylinder(f"sauce_cap_{i}", 22, 24), *CAP), x=bx, z=126)
            parts.extend([bottle, cap])

    return s3d.assembly("caddy_hotsauce_wooden", *parts)
