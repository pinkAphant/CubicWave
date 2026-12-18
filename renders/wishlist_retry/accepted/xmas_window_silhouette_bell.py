"""Metric 360x30x420 mm lighted window suction-cup neon bell silhouette."""
import sand3d as s3d

CLEAR = ("plastic", "#e6f4f8")
GOLD = ("light", "#ffe45e")
RED = ("light", "#ff3b30")


def build():
    parts = []
    # Clear plastic frame tracing twin bells and bow (360 x 30 x 420)
    parts.append(s3d.at(s3d.material(s3d.box("frame_top_bar", 360, 30, 16), *CLEAR), z=404))
    parts.append(s3d.at(s3d.material(s3d.box("frame_bot_bar", 360, 30, 16), *CLEAR), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("frame_l_post", 16, 30, 388), *CLEAR), x=-172, z=16))
    parts.append(s3d.at(s3d.material(s3d.box("frame_r_post", 16, 30, 388), *CLEAR), x=172, z=16))

    # Glowing gold rope tubes for twin bells (y=0, z=8..404)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("bell_left_body", 110, 180), *GOLD), x=-80, z=20))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bell_left_lip", 130, 24), *GOLD), x=-80, z=8))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bell_right_body", 110, 180), *GOLD), x=80, z=20))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bell_right_lip", 130, 24), *GOLD), x=80, z=8))
        parts.append(s3d.at(s3d.material(s3d.sphere("bow_knot", 48), *RED), z=180))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bow_loop_l", 44, 80), *RED), x=-65, z=204, ry=45))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bow_loop_r", 44, 80), *RED), x=65, z=204, ry=-45))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bow_tail_l", 24, 140), *RED), x=-35, z=140, ry=-20))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bow_tail_r", 24, 140), *RED), x=35, z=140, ry=20))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ribbon_arch", 24, 160), *RED), z=280, ry=90))

    return s3d.assembly("xmas_window_silhouette_bell", *parts)
