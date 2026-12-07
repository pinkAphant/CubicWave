"""kit_cereal_box — bright marigold cereal box with banner, medallion, flaps."""
import sand3d as s3d

MARIGOLD = ("plastic", "#F0B429")
CRIMSON = ("plastic", "#D23A2E")
BLUE = ("plastic", "#2D629C")


def build():
    parts = []
    body = s3d.at(s3d.box("cereal_box_body", 200, 72, 300), z=0)
    parts.append(s3d.material(body, *MARIGOLD))
    banner = s3d.at(s3d.box("crimson_top_banner", 196, 10, 52), y=-35, z=238)
    parts.append(s3d.material(banner, *CRIMSON))
    with s3d.facets(8):
        medallion = s3d.at(s3d.cylinder("mascot_medallion", 110, 8),
                           y=-32, z=140)
        medallion = s3d.at(medallion, rx=90)
        parts.append(s3d.material(medallion, *BLUE))
    flap_a = s3d.at(s3d.box("top_flap_left", 98, 70, 10), x=-49, z=294)
    parts.append(s3d.material(flap_a, *MARIGOLD))
    flap_b = s3d.at(s3d.box("top_flap_right", 98, 70, 10), x=47, z=293)
    parts.append(s3d.material(flap_b, *MARIGOLD))
    return s3d.assembly("kit_cereal_box", *parts)
