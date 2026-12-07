"""Chunky concert brass upright tuba standing bell-up at z=0."""
import sand3d as s3d

BRASS = ("brass", "#DFB246")
CHROME = ("chrome", "#D4DCE0")


def build():
    parts = []
    # Broad flat-trimmed bottom bow base at z=0..160 (520 x 460)
    with s3d.facets(12):
        bottom_bow = s3d.at(
            s3d.material(s3d.cylinder("tuba_bottom_bow", 220, 380), *BRASS),
            x=-190,
            z=110,
            ry=90,
        )
        # Main coiled tapered brass horn loop expanding to 440 mm flared bell overhead (z=110..1020)
        bell_lower = s3d.at(
            s3d.material(s3d.cone("tuba_bell_lower", 180, 480, d2=260), *BRASS),
            x=-130,
            z=160,
        )
        bell_flare = s3d.at(
            s3d.material(s3d.cone("tuba_bell_flare", 260, 380, d2=440), *BRASS),
            x=-40,
            z=640,
        )
        # Nested inner tuning branches
        outer_branch = s3d.at(
            s3d.material(s3d.cylinder("tuba_outer_branch", 110, 560), *BRASS),
            x=140,
            z=160,
        )
        inner_branch = s3d.at(
            s3d.material(s3d.cylinder("tuba_inner_branch", 74, 480), *BRASS),
            x=20,
            y=90,
            z=180,
        )
        top_loop = s3d.at(
            s3d.material(s3d.cylinder("tuba_top_loop", 96, 240), *BRASS),
            x=-60,
            y=90,
            z=680,
            ry=90,
        )
        parts.extend([bottom_bow, bell_lower, bell_flare, outer_branch, inner_branch, top_loop])

    # Structural valve braces linking main bell, branches, and valve cluster
    for bz in (430, 510):
        brace = s3d.at(s3d.material(s3d.box(f"tuba_valve_brace_{bz}", 260, 170, 18), *BRASS), x=10, y=-70, z=bz)
        parts.append(brace)

    # Front 3-piston chrome-capped valve cluster (width <= 520 mm, depth <= 460 mm)
    with s3d.facets(8):
        for i in range(3):
            vx = -40 + i * 44
            casing = s3d.at(
                s3d.material(s3d.cylinder(f"tuba_valve_casing_{i + 1}", 34, 150), *BRASS),
                x=vx,
                y=-140,
                z=400,
            )
            cap = s3d.at(
                s3d.material(s3d.cylinder(f"tuba_valve_cap_{i + 1}", 30, 26), *CHROME),
                x=vx,
                y=-140,
                z=550,
            )
            parts.extend([casing, cap])

        # Mouthpiece leadpipe on +X side (staying within x<=+260 and y>=-240)
        leadpipe = s3d.at(
            s3d.material(s3d.cylinder("tuba_leadpipe", 22, 160), *BRASS),
            x=100,
            y=-140,
            z=500,
            ry=90,
        )
        mouthpipe_elbow = s3d.at(
            s3d.material(s3d.cylinder("tuba_mouthpipe_elbow", 20, 64), *BRASS),
            x=210,
            y=-140,
            z=500,
            rx=90,
        )
        mouthpiece = s3d.at(
            s3d.material(s3d.cone("tuba_mouthpiece", 18, 44, d2=32), *CHROME),
            x=210,
            y=-196,
            z=500,
            rx=90,
        )
        parts.extend([leadpipe, mouthpipe_elbow, mouthpiece])

    return s3d.assembly("inst_tuba_upright", *parts)
