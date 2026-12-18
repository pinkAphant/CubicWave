"""Compact pocket capsule massager standing upright on a brushed steel base cap."""
import sand3d as s3d

STEEL = ("brushed_steel", "#A4ACB6")
PINK = ("glossy_plastic", "#C94C7C")
CHROME = ("chrome", "#E0E4E8")


def build():
    with s3d.facets(20):
        base_cap = s3d.at(
            s3d.material(s3d.cylinder("base_cap", 36, 12), *STEEL),
            z=0,
        )
        body = s3d.at(
            s3d.material(s3d.cone("tapered_body", 36, 108, d2=20), *PINK),
            z=12,
        )
        button = s3d.at(
            s3d.material(s3d.cylinder("power_button", 10, 12), *CHROME),
            y=-14,
            z=48,
            rx=90,
        )

    return s3d.assembly("massager_mini_bullet", base_cap, body, button)
