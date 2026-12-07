"""Compact 1.8 m commercial brushed_steel exhaust hood with baffle filters and work light."""
import sand3d as s3d

BRUSHED = ("brushed_steel", "#C0C8D0")
ALUM = ("aluminium", "#AEB6BE")
LIGHT = ("light", "#FFF4D4")

W, D, H = 1800, 1050, 620


def build():
    parts = []
    # Open-bottom chamfered canopy (1800 x 1050 x 480 at z=0..480)
    canopy_outer = s3d.extrude("exhaust_canopy_body", s3d.rect(1800, 1050, chamfer=18), 480)
    canopy_outer = s3d.at(s3d.material(canopy_outer, *BRUSHED), z=0)
    plenum_cut = s3d.at(s3d.box("underside_plenum_cavity", 1720, 970, 420), x=0, y=0, z=0)
    canopy = s3d.cut(canopy_outer, plenum_cut)
    parts.append(canopy)

    # Top square flue riser collar at z=476 .. 620
    flue = s3d.at(s3d.material(s3d.box("top_flue_riser_collar", 440, 440, 144), *BRUSHED), x=0, y=140, z=476)
    parts.append(flue)

    # 3 sloped grooved aluminium baffle filters anchored into plenum ceiling (z=420)
    for f_i, fx in enumerate((-530, 0, 530)):
        baffle = s3d.at(
            s3d.material(s3d.box(f"baffle_filter_{f_i+1}", 480, 32, 380), *ALUM),
            x=fx, y=270, z=130, rx=34,
        )
        parts.append(baffle)

    # Central warm light work strip under canopy
    light_strip = s3d.at(s3d.material(s3d.box("work_light_strip", 1420, 90, 22), *LIGHT), x=0, y=-180, z=406)
    parts.append(light_strip)

    return s3d.assembly("diner_range_hood_1800", *parts)
