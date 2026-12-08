"""Tropical bamboo & palm-thatch tiki rum bar shack with pitched roof."""
import sand3d as s3d

BAMBOO = ("pine", "#A6894E")
THATCH = ("oak", "#C49B63")
WOOD = ("walnut", "#5E3A20")
ACCENT = ("painted_metal", "#2A9D8F")


def build():
    parts = []
    # Main counter base seated at z=0
    counter_base = s3d.at(
        s3d.material(s3d.box("rum_shack_counter_base", 2200, 620, 960), *BAMBOO),
        y=220,
        z=0,
    )
    counter_top = s3d.at(
        s3d.material(s3d.box("rum_shack_counter_top", 2240, 700, 56), *WOOD),
        y=200,
        z=960,
    )
    parts.extend([counter_base, counter_top])

    # Rear bottle shelf & thatch roof posts
    for idx, px in enumerate((-1020, 1020)):
        post = s3d.at(
            s3d.material(s3d.box(f"rum_shack_post_{idx}", 90, 90, 2200), *BAMBOO),
            x=px,
            y=420,
            z=0,
        )
        parts.append(post)

    back_shelf = s3d.at(
        s3d.material(s3d.box("rum_shack_back_shelf", 2040, 220, 44), *WOOD),
        y=420,
        z=1320,
    )
    parts.append(back_shelf)

    # Pitched thatch roof (2 sloped planes)
    roof_l = s3d.at(
        s3d.material(s3d.box("rum_shack_roof_l", 2200, 820, 64), *THATCH),
        y=-180,
        z=2180,
        rx=24,
    )
    roof_r = s3d.at(
        s3d.material(s3d.box("rum_shack_roof_r", 2200, 820, 64), *THATCH),
        y=420,
        z=2180,
        rx=-24,
    )
    parts.extend([roof_l, roof_r])

    # Two barstools
    with s3d.facets(8):
        for idx, sx in enumerate((-620, 620)):
            stool = s3d.at(
                s3d.material(s3d.cylinder(f"rum_shack_stool_{idx}", 320, 80), *ACCENT),
                x=sx,
                y=-380,
                z=620,
            )
            leg = s3d.at(
                s3d.material(s3d.cylinder(f"rum_shack_stool_leg_{idx}", 64, 620), *WOOD),
                x=sx,
                y=-380,
                z=0,
            )
            parts.extend([stool, leg])

    return s3d.assembly("wf_carnival_palm_thatch_rum_shack", *parts)
