"""Precision 6-dial decade resistance box with oak case and brass knobs."""
import sand3d as s3d

OAK = ("oak", "#7A5836")
BAKELITE = ("plastic", "#222428")
BRASS = ("brass", "#C49A42")
STEEL = ("steel", "#34383E")

W, D, H = 260, 180, 115


def build():
    parts = []
    # Oak base case (260 x 180 x 82)
    case = s3d.at(s3d.material(s3d.box("oak_case", W, D, 82), *OAK), z=0)
    parts.append(case)

    # Bakelite top deck (252 x 172 x 12 at z=82..94)
    deck = s3d.at(s3d.material(s3d.box("bakelite_deck", 252, 172, 12), *BAKELITE), z=82)
    parts.append(deck)

    # Six brass rotary selector knobs (d=28, h=21 at z=94..115)
    with s3d.facets(8):
        for i in range(6):
            kx = -90 + i * 36
            knob = s3d.at(s3d.material(s3d.cylinder(f"selector_knob_{i}", 28, 21), *BRASS), x=kx, y=-34, z=94)
            parts.append(knob)

        # Twin binding posts on right (x=108)
        for j, py in enumerate((-36, 36)):
            post = s3d.at(s3d.material(s3d.cylinder(f"binding_post_{j}", 20, 24), *BRASS), x=108, y=py, z=91)
            parts.append(post)

    # Front steel range switch plate
    plate = s3d.at(s3d.material(s3d.box("range_switch_plate", 140, 10, 34), *STEEL), x=-20, y=-86, z=24)
    parts.append(plate)

    return s3d.assembly("oscilloscope_decade_resistor_box", *parts)
