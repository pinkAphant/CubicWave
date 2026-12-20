"""Stylized low-poly velvet-rope stanchion pair with a draped braided rope."""
import sand3d as s3d

WIDTH = 1450
DEPTH = 380
HEIGHT = 980
BRASS = ("brass", "#d4a83a")
VELVET = ("velvet", "#a81c24")


def build():
    parts = []
    with s3d.facets(6):
        for side, x in (("left", -650), ("right", 650)):
            base = s3d.at(s3d.material(s3d.cylinder(f"stanchion_base_{side}", 340, 45), *BRASS), x=x, z=0)
            collar = s3d.at(s3d.material(s3d.cylinder(f"stanchion_collar_{side}", 100, 60), *BRASS), x=x, z=45)
            post = s3d.at(s3d.material(s3d.cylinder(f"stanchion_post_{side}", 48, 835), *BRASS), x=x, z=105)
            cap = s3d.at(s3d.material(s3d.dome(f"stanchion_cap_{side}", 100, 40), *BRASS), x=x, z=940)
            parts.extend((base, collar, post, cap))
        rope_points = [(-650, 0, 790), (-430, 0, 700), (-215, 0, 650), (0, 0, 635), (215, 0, 650), (430, 0, 700), (650, 0, 790)]
        rope = s3d.material(s3d.wire("draped_velvet_rope", rope_points, 36), *VELVET)
        parts.append(rope)
    return s3d.assembly("ev_vip_lounge_vip_rope_stanchion", *parts)
