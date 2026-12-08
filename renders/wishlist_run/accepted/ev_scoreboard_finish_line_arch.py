"""Stylized low-poly inflatable marathon finish-line gantry with suspended race timer."""
import sand3d as s3d

BLUE = ("painted_metal", "#265898")
WHITE = ("painted_metal", "#F4F6F8")
RED = ("light", "#FF3828")
DARK = ("painted_metal", "#1E2228")


def build():
    parts = []
    # Inflatable-style faceted finish-line gantry (3000 x 680 x 2950)
    with s3d.facets(10):
        for side, sx in [("left", -1320), ("right", 1320)]:
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"gantry_pillar_{side}", 360, 2600), *BLUE), x=sx, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pillar_base_{side}", 420, 80), *DARK), x=sx, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("finish_arch_beam", 360, 2640), *BLUE), x=-1320, z=2770, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("arch_stripe_l", 376, 220), *WHITE), x=-960, z=2770, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("arch_stripe_r", 376, 220), *WHITE), x=740, z=2770, ry=90))

    # Suspended race timer display
    parts.append(s3d.at(s3d.material(s3d.box("timer_housing", 960, 140, 340), *DARK), y=-120, z=2260))
    parts.append(s3d.at(s3d.material(s3d.box("timer_led_screen", 840, 24, 220), *RED), y=-192, z=2320))

    return s3d.assembly("ev_scoreboard_finish_line_arch", *parts)
