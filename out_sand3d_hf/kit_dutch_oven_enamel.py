"""Chunky heirloom enameled Dutch oven pot with stepped lid on prismatic joint lid_lift."""
import sand3d as s3d

ENAMEL_RED = ("painted_metal", "#C9342B")
ENAMEL_CREAM = ("painted_metal", "#F4EFE3")
BRASS = ("brass", "#D9AE50")


def build():
    with s3d.facets(12):
        # Pot body: 240mm dia x 135mm tall, red outer shell + cream inner liner (stepped 5mm below rim)
        outer = s3d.cylinder("dutch_oven_outer", 240, 135)
        outer_cut = s3d.at(s3d.cylinder("dutch_oven_outer_cut", 214, 125), x=0, y=0, z=14)
        pot_red = s3d.at(s3d.material(s3d.cut(outer, outer_cut), *ENAMEL_RED), x=0, y=0, z=0)

        inner = s3d.cylinder("dutch_oven_inner", 214, 116)
        inner_cut = s3d.at(s3d.cylinder("dutch_oven_inner_cut", 190, 106), x=0, y=0, z=12)
        pot_cream = s3d.at(s3d.material(s3d.cut(inner, inner_cut), *ENAMEL_CREAM), x=0, y=0, z=14)

    # Twin thick side ear handles spanning 300mm total width
    ear_l = s3d.at(
        s3d.material(s3d.chamfer(s3d.box("ear_handle_left", 42, 76, 20), 4), *ENAMEL_RED),
        x=-129,
        y=0,
        z=96,
    )
    ear_r = s3d.at(
        s3d.material(s3d.chamfer(s3d.box("ear_handle_right", 42, 76, 20), 4), *ENAMEL_RED),
        x=129,
        y=0,
        z=96,
    )

    # Stepped enameled lid + brass knob on prismatic joint lid_lift
    with s3d.facets(12):
        lid_rim = s3d.at(
            s3d.material(s3d.cylinder("dutch_oven_lid_rim", 242, 16), *ENAMEL_RED),
            x=0,
            y=0,
            z=135,
        )
        lid_dome = s3d.at(
            s3d.material(s3d.cone("dutch_oven_lid_dome", 218, 16, d2=160), *ENAMEL_RED),
            x=0,
            y=0,
            z=151,
        )
    with s3d.facets(8):
        knob_stem = s3d.at(
            s3d.material(s3d.cylinder("lid_knob_stem", 18, 10), *BRASS),
            x=0,
            y=0,
            z=167,
        )
        knob_cap = s3d.at(
            s3d.material(s3d.cylinder("lid_knob_cap", 34, 10), *BRASS),
            x=0,
            y=0,
            z=175,
        )

    lid_grp = s3d.group("dutch_oven_lid_group", lid_rim, lid_dome, knob_stem, knob_cap)
    s3d.joint(
        "lid_lift",
        lid_grp,
        on=s3d.bbox(pot_red, "+Z"),
        kind="prismatic",
        axis="Z",
        range=(0, 120),
    )

    return s3d.assembly("kit_dutch_oven_enamel", pot_red, pot_cream, ear_l, ear_r, lid_grp)
