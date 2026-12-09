"""mod_6point_tubular_rollcage — 1380x1980x1140 mm 6-point welded tubular roll cage.

Seated at z=0: `painted_metal` (#d85824) main hoop with diagonal X-brace, front A-pillar bars,
roof halo, and rear downbars (`s3d.facets(10)`).
"""
import sand3d as s3d

ORANGE = ("painted_metal", "#D85824")
STEEL = ("brushed_steel", "#9AA0A6")

TUBE = 40


def build():
    parts = []
    # main hoop: two uprights + top bar at the rear (y = +970)
    for sx in (-1, 1):
        parts.append(s3d.material(s3d.at(s3d.box(f"main_hoop_upright_{sx}", TUBE, TUBE, 1100),
                                         x=sx * 670, y=970, z=0), *ORANGE))
    parts.append(s3d.material(s3d.at(s3d.box("main_hoop_top", 1380, TUBE, TUBE),
                                      y=970, z=1100), *ORANGE))
    # diagonal X-brace across the main hoop opening
    parts.append(s3d.material(s3d.wire("x_brace_a", [(-650, 970, 20), (650, 970, 1120)], 24), *STEEL))
    parts.append(s3d.material(s3d.wire("x_brace_b", [(650, 970, 20), (-650, 970, 1120)], 24), *STEEL))
    # front A-pillar bars rising from the floor pan to the roof halo
    for sx in (-1, 1):
        parts.append(s3d.material(s3d.wire(f"a_pillar_{sx}", [(sx * 670, 970, 0), (sx * 670, -970, 1100)], TUBE), *ORANGE))
    # roof halo rails along the top of the A-pillars
    for sx in (-1, 1):
        parts.append(s3d.material(s3d.at(s3d.box(f"roof_halo_{sx}", TUBE, 1980, TUBE),
                                         x=sx * 670, z=1100), *ORANGE))
    # rear downbars tying the main hoop to the floor
    for sx in (-1, 1):
        parts.append(s3d.material(s3d.at(s3d.box(f"rear_downbar_{sx}", TUBE, TUBE, 1100),
                                         x=sx * 300, y=970, z=0), *ORANGE))
    return s3d.assembly("mod_6point_tubular_rollcage", *parts)
