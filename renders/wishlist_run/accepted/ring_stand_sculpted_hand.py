"""Minimalist faceted ceramic open-hand ring display sculpture with five upright finger pegs."""
import sand3d as s3d

WIDTH = 94
DEPTH = 86
HEIGHT = 198
CERAMIC = ("ceramic", "#EDEAE4")


def build():
    parts = []
    with s3d.facets(12):
        # Round plinth seated flush at z=0
        plinth = s3d.at(
            s3d.material(s3d.cylinder("sculpture_plinth", 86, 18), *CERAMIC),
            x=0,
            y=0,
            z=0,
        )
        parts.append(plinth)

    # Sculpted palm block (94 x 56 x 68 at z=18..86)
    palm = s3d.at(
        s3d.material(s3d.box("sculpted_palm", WIDTH, 56, 68), *CERAMIC),
        x=0,
        y=10,
        z=18,
    )
    parts.append(palm)

    # Five upright finger pegs (4 mm gaps, reaching z=198)
    peg_specs = [
        ("finger_pinky", -34, 104, -10),
        ("finger_ring", -12, 124, -4),
        ("finger_middle", 10, 132, 0),
        ("finger_index", 32, 118, 4),
        ("finger_thumb", -42, 68, -24),
    ]
    with s3d.facets(8):
        for name, px, top_z, py in peg_specs:
            peg_h = top_z - 86
            peg = s3d.at(
                s3d.material(s3d.cylinder(name, 16, peg_h), *CERAMIC),
                x=px,
                y=py,
                z=86,
            )
            parts.append(peg)

    return s3d.assembly("ring_stand_sculpted_hand", *parts)
