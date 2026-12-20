"""Civil-defense CDV-700 style analog survey meter."""
import sand3d as s3d

OCHRE = ("painted_metal", "#C69828")
CHROME = ("chrome", "#CFD6DC")
STEEL = ("brushed_steel", "#969CA2")
BLACK = ("plastic", "#222428")


def build():
    parts = []
    # Rounded ochre die-cast case (230 x 125 x 175 mm)
    case = s3d.at(s3d.material(s3d.box("case_body", 230, 125, 118), *OCHRE), z=0)
    parts.append(case)

    # Chrome tubular handle (z=118..175)
    with s3d.facets(8):
        h_bar = s3d.at(s3d.material(s3d.cylinder("handle_bar", 16, 200), *CHROME), x=-100, z=167, ry=90)
        h_l = s3d.at(s3d.material(s3d.cylinder("handle_post_l", 14, 52), *CHROME), x=-90, z=116)
        h_r = s3d.at(s3d.material(s3d.cylinder("handle_post_r", 14, 52), *CHROME), x=90, z=116)
        parts.extend([h_bar, h_l, h_r])

    # Large range selector knob on front face
    with s3d.facets(8):
        knob = s3d.at(s3d.material(s3d.cylinder("range_knob", 44, 24), *BLACK), x=-65, y=-60, z=58, rx=90)
        parts.append(knob)

    # Cylindrical brushed_steel GM tube wand on right side
    with s3d.facets(12):
        wand = s3d.at(s3d.material(s3d.cylinder("gm_wand", 28, 140), *STEEL), x=100, y=0, z=10, rx=90)
        parts.append(wand)

    return s3d.assembly("geiger_military_cdv700", *parts)
