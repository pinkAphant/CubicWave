"""Slide-lid oak dominoes box half-open revealing stacked double-six tiles."""
import sand3d as s3d

OAK = ("oak", "#946A42")
IVORY = ("plastic", "#F2EEE4")
EBONY = ("plastic", "#22252A")


def build():
    parts = []
    # Box outer shell: 196 x 78 x 44 at z=0..44 (hollowed interior)
    outer_box = s3d.at(s3d.material(s3d.box("oak_domino_box", 196, 78, 44), *OAK), z=0)
    inner_cut = s3d.at(s3d.box("box_cavity_cut", 180, 62, 36), z=8)
    box_shell = s3d.cut(outer_box, inner_cut)
    parts.append(box_shell)

    # Stacked ivory double-six domino tiles inside (z=8..32)
    for i in range(4):
        tile = s3d.at(
            s3d.material(s3d.box(f"domino_stack_{i}", 42, 72, 10), *IVORY),
            x=-66 + i * 44,
            z=8,
        )
        parts.append(tile)

    # Half-open sliding oak lid resting on top (z=44..56)
    lid = s3d.at(
        s3d.material(s3d.box("sliding_oak_lid", 196, 78, 12), *OAK),
        z=44,
    )
    parts.append(lid)

    # A few ebony pips on the top of the lid domino stack
    with s3d.facets(4):
        for i in range(4):
            pip = s3d.at(
                s3d.material(s3d.cylinder(f"ebony_pip_{i}", 10, 10), *EBONY),
                x=-66 + i * 44,
                z=54,
            )
            parts.append(pip)

    return s3d.assembly("dominoes_wood_box", *parts)
