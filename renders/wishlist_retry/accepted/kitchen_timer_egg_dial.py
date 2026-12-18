"""64x64x84 mm mechanical egg-shaped rotary kitchen dial timer."""
import sand3d as s3d

CERAMIC = ("ceramic", "#F2F4F6")
RED = ("painted_metal", "#D93838")
STEEL = ("brushed_steel", "#C4CCD2")


def build():
    with s3d.facets(8):
        # Egg-shaped ceramic body (64 dia x 68 mm tall at z=0..68)
        egg_body = s3d.at(
            s3d.material(s3d.sphere("timer_egg_body", 64), *CERAMIC),
            z=0,
        )

        # Red 60-minute scale ring around the equator (z=28..44)
        scale_ring = s3d.at(
            s3d.material(s3d.tube("timer_scale_ring", 64, 54, 16), *RED),
            z=28,
        )

        # Brushed steel rotary knob on top (z=64..84)
        knob = s3d.at(
            s3d.material(s3d.cylinder("timer_top_knob", 24, 20), *STEEL),
            z=64,
        )

    return s3d.assembly("kitchen_timer_egg_dial", egg_body, scale_ring, knob)
