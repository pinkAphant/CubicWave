"""Floor-standing industrial cyclone dust collector (960x960x2580 mm).

4-post frame with crossbars, lower steel drum, tapered blue cyclone cone with
tangential intake, top blower housing + motor, side pleated canister filter.
"""
import sand3d as s3d

DARK = ("painted_metal", "#343A42")
BLUE = ("painted_metal", "#2664A8")
STEEL = ("brushed_steel", "#A8B0B8")
WHITE = ("fabric", "#EAEAE4")


def build():
  with s3d.facets(10):
    parts = []
    for tag, x, y in (("fl", 250, 250), ("fr", -250, 250), ("rl", 250, -250), ("rr", -250, -250)):
        parts.append(s3d.at(s3d.material(s3d.cylinder("frame_post_" + tag, 50, 560), *DARK), x=x, y=y, z=4))
    parts.append(s3d.at(s3d.material(s3d.box("frame_bar_a", 520, 50, 40), *DARK), y=260, z=100))
    parts.append(s3d.at(s3d.material(s3d.box("frame_bar_b", 520, 50, 40), *DARK), y=-260, z=100))

    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("dust_drum", 700, 770), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_rib_a", 960, 40), *STEEL), z=170))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_rib_b", 960, 40), *STEEL), z=580))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_lid", 720, 60), *STEEL), z=770))

    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cone("cyclone_cone", 680, 1040, d2=180), *BLUE), z=830))
    parts.append(s3d.at(s3d.material(s3d.cylinder("cone_collar", 700, 80), *BLUE), z=810))
    parts.append(s3d.at(s3d.material(s3d.cylinder("intake_collar", 300, 200), *BLUE), ry=90, x=240, z=1250))

    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("blower_neck", 240, 400), *DARK), z=1700))
        parts.append(s3d.at(s3d.material(s3d.dome("blower_housing", 500, 250), *DARK), z=1900))
    parts.append(s3d.at(s3d.material(s3d.cylinder("blower_motor", 220, 430), *BLUE), z=2150))
    parts.append(s3d.at(s3d.material(s3d.box("motor_terminal", 120, 120, 70), *DARK), y=120, z=2500))

    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("canister_filter", 350, 700), *WHITE), x=-305, y=305, z=1000))
        for i in range(6):
            parts.append(s3d.at(s3d.material(s3d.cylinder("filter_pleat_%d" % i, 351, 26), *WHITE), x=-305, y=305, z=1050 + i * 110))
    parts.append(s3d.at(s3d.material(s3d.cylinder("filter_cap", 350, 40), *DARK), x=-305, y=305, z=1690))
    parts.append(s3d.at(s3d.material(s3d.box("filter_bracket", 80, 80, 560), *DARK), x=-310, y=310, z=540))

    return s3d.assembly("ind_dust_collector_cyclone", *parts)
