"""Tropical mango-wood tiki bar counter with slatted apron, brass footrail, thatched canopy, and articulated cabinet doors."""
import sand3d as s3d

W, D, H = 1600, 680, 2150
BASE_H = 1020
TOP_T = 40
POST_W = 70
CANOPY_Z = 1920

TEAK = ("walnut", "#6E4222")
BAMBOO = ("birch", "#D4AE68")
MANGO = ("painted_metal", "#F5A623")
CORAL = ("painted_metal", "#E5593F")
LEAF = ("leaf", "#2E7D4F")
BRASS = ("brass", "#D8A84E")
THATCH = ("pine", "#C69C53")


def build():
    parts = []
    # Main bar carcass with rear recessed cabinet cavity
    carcass = s3d.box("bar_carcass", W - 80, D - 100, BASE_H - TOP_T)
    cavity = s3d.at(s3d.box("bar_cavity_tool", W - 160, D - 140, BASE_H - TOP_T - 80), y=40, z=40)
    carcass = s3d.cut(carcass, cavity)
    s3d.material(carcass, *TEAK)
    s3d.at(carcass, z=0)
    parts.append(carcass)

    # Center vertical divider inside cabinet
    divider = s3d.at(s3d.material(s3d.box("cabinet_divider", 24, D - 150, BASE_H - TOP_T - 80), *TEAK), z=40)
    parts.append(divider)

    # Front decorative bamboo slats flush against -Y face of carcass (y = -(D-100)/2 = -290)
    front_y = -(D - 100) // 2
    for i in range(18):
        sx = -680 + i * 80
        slat = s3d.at(
            s3d.material(s3d.box(f"front_bamboo_slat_{i}", 36, 20, BASE_H - TOP_T - 120), *BAMBOO),
            x=sx, y=front_y - 10, z=60,
        )
        parts.append(slat)

    # Carved mango emblem plaque on front center
    plaque = s3d.at(
        s3d.material(s3d.box("mango_crest_plaque", 320, 24, 180), *MANGO),
        y=front_y - 22, z=480,
    )
    parts.append(plaque)
    with s3d.facets(12):
        crest_leaf = s3d.at(
            s3d.material(s3d.cylinder("crest_leaf_disc", 64, 24), *LEAF),
            x=60, y=front_y - 34, z=560, rx=90,
        )
        parts.append(crest_leaf)

    # Brass footrail along front
    with s3d.facets(12):
        for i, bx in enumerate((-560, 0, 560)):
            bracket = s3d.at(
                s3d.material(s3d.box(f"footrail_bracket_{i}", 24, 90, 24), *BRASS),
                x=bx, y=front_y - 45, z=140,
            )
            parts.append(bracket)
        rail = s3d.at(
            s3d.material(s3d.cylinder("brass_footrail", 32, W - 200), *BRASS),
            x=0, y=front_y - 90, z=140, ry=90,
        )
        parts.append(rail)

    # Overhanging bar counter top
    counter = s3d.at(
        s3d.material(s3d.box("bar_counter_top", W, D, TOP_T), *TEAK),
        z=BASE_H - TOP_T,
    )
    parts.append(counter)

    # Two rear/side canopy support posts seated on counter top
    post_h = CANOPY_Z - BASE_H
    for tag, px in (("l", -W // 2 + 90), ("r", W // 2 - 90)):
        post = s3d.at(
            s3d.material(s3d.box(f"canopy_post_{tag}", POST_W, POST_W, post_h), *TEAK),
            x=px, y=-120, z=BASE_H,
        )
        parts.append(post)

    # Angled canopy roof deck + coral fascia trim (offset vertically & forward to avoid coplanar overlap)
    canopy_base = s3d.at(
        s3d.material(s3d.box("canopy_roof_beam", W + 80, D + 140, 50), *TEAK),
        y=-40, z=CANOPY_Z,
    )
    canopy_thatch = s3d.at(
        s3d.material(s3d.wedge("canopy_thatch_gable", W + 120, D + 180, 180, top=40), *THATCH),
        y=-40, z=CANOPY_Z + 50,
    )
    fascia = s3d.at(
        s3d.material(s3d.box("canopy_coral_fascia", W + 100, 24, 56), *CORAL),
        y=-D // 2 - 122, z=CANOPY_Z - 12,
    )
    parts.extend([canopy_base, canopy_thatch, fascia])

    # Articulated rear cabinet doors seated flush against +Y face (rear_y = +290)
    rear_y = (D - 100) // 2
    for tag, dx, axis, anchor in (("l", -355, "-Z", "-X+Y-Z"), ("r", 355, "Z", "+X+Y-Z")):
        panel = s3d.at(
            s3d.material(s3d.box(f"cabinet_door_{tag}", 690, 24, BASE_H - TOP_T - 90), *MANGO),
            x=dx, y=rear_y + 12, z=45,
        )
        knob_x = dx + 270 if tag == "l" else dx - 270
        knob = s3d.at(
            s3d.material(s3d.box(f"door_pull_{tag}", 28, 28, 80), *BRASS),
            x=knob_x, y=rear_y + 38, z=480,
        )
        door_grp = s3d.group(f"cabinet_door_grp_{tag}", panel, knob)
        s3d.joint(
            f"tiki_door_hinge_{tag}",
            door_grp,
            on=s3d.bbox(carcass, anchor),
            kind="revolute",
            axis=axis,
            range=(0, 105),
        )
        parts.append(door_grp)

    return s3d.assembly("mng_sunburst_tiki_bar", *parts)
