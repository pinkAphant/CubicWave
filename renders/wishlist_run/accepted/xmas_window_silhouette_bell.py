"""Lighted window suction-cup neon bell silhouette with twin bells and bow."""
import sand3d as s3d

CLEAR = ("plastic", "#e6f4f8")
GOLD = ("light", "#ffe45e")
RED = ("light", "#ff3b30")


def build():
    parts = []
    # Clear plastic frame tracing twin bells and bow (360 x 30 x 420)
    parts.append(s3d.at(s3d.material(s3d.box("frame_top_bar", 360, 12, 16), *CLEAR), z=404))
    parts.append(s3d.at(s3d.material(s3d.box("frame_bot_bar", 360, 12, 16), *CLEAR), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("frame_left_post", 16, 12, 404), *CLEAR), x=-172, z=8))
    parts.append(s3d.at(s3d.material(s3d.box("frame_right_post", 16, 12, 404), *CLEAR), x=172, z=8))

    # Twin glowing gold bell bodies and red bows
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("bell_left", 110, 150, d2=44), *GOLD), x=-76, z=110))
        parts.append(s3d.at(s3d.material(s3d.sphere("clapper_left", 36), *RED), x=-76, z=74))
        parts.append(s3d.at(s3d.material(s3d.cone("bell_right", 110, 150, d2=44), *GOLD), x=76, z=110))
        parts.append(s3d.at(s3d.material(s3d.sphere("clapper_right", 36), *RED), x=76, z=74))
        parts.append(s3d.at(s3d.material(s3d.sphere("bow_knot", 56), *RED), z=260))
        parts.append(s3d.at(s3d.material(s3d.sphere("bow_loop_l", 64), *RED), x=-48, z=250))
        parts.append(s3d.at(s3d.material(s3d.sphere("bow_loop_r", 64), *RED), x=48, z=250))

    return s3d.assembly("xmas_window_silhouette_bell", *parts)
