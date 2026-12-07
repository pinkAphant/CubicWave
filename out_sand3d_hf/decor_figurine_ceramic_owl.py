"""Retro 1970s glazed celadon ceramic shelf owl figurine with ochre feet and amber beak."""
import sand3d as s3d

CELADON = ("ceramic", "#7B9C86")
CREAM = ("ceramic", "#EFE7D4")
OCHRE = ("ceramic", "#C88A36")
YELLOW = ("ceramic", "#E5B23E")
BLACK = ("ceramic", "#222428")
AMBER = ("ceramic", "#D9822B")


def build():
    parts = []
    # Twin ochre feet at z=0
    for side, sx in [("left", -24), ("right", 24)]:
        foot = s3d.at(
            s3d.material(s3d.box(f"owl_foot_{side}", 24, 34, 14), *OCHRE),
            x=sx,
            y=-10,
            z=0,
        )
        parts.append(foot)

    # Chunky 12-gon egg torso
    with s3d.facets(12):
        r0 = s3d.at(s3d.circle(72), z=12)
        r1 = s3d.at(s3d.circle(106), z=74)
        r2 = s3d.at(s3d.circle(92), z=152)
        r3 = s3d.at(s3d.circle(46), z=188)
        torso = s3d.material(s3d.loft("owl_egg_torso", r0, r1, r2, r3), *CELADON)
        parts.append(torso)

    with s3d.facets(8):
        # Cream breast relief lobe
        breast = s3d.at(
            s3d.material(s3d.sphere("owl_cream_breast", 78), *CREAM),
            y=-20,
            z=44,
        )
        parts.append(breast)

        # Flared side wing relief lobes (width 124 mm total)
        for side, sx in [("left", -48), ("right", 48)]:
            wing = s3d.at(
                s3d.material(s3d.cylinder(f"owl_wing_{side}", 28, 76), *CELADON),
                x=sx,
                y=4,
                z=52,
            )
            parts.append(wing)

    with s3d.facets(6):
        # Twin pointed ear tufts reaching z=204
        for side, sx in [("left", -26), ("right", 26)]:
            tuft = s3d.at(
                s3d.material(s3d.cone(f"owl_ear_tuft_{side}", 24, 32, d2=4), *CELADON),
                x=sx,
                y=-4,
                z=172,
            )
            parts.append(tuft)

        # Concentric yellow-and-black round eyes
        for side, sx in [("left", -22), ("right", 22)]:
            eye_outer = s3d.at(
                s3d.material(s3d.cylinder(f"owl_eye_yellow_{side}", 34, 10), *YELLOW),
                x=sx,
                y=-46,
                z=136,
                rx=90,
            )
            eye_pupil = s3d.at(
                s3d.material(s3d.cylinder(f"owl_eye_pupil_{side}", 16, 10), *BLACK),
                x=sx,
                y=-51,
                z=145,
                rx=90,
            )
            parts.extend([eye_outer, eye_pupil])

    # Triangular amber beak
    beak = s3d.at(
        s3d.material(s3d.wedge("owl_amber_beak", 20, 22, 22), *AMBER),
        y=-52,
        z=118,
        rx=180,
    )
    parts.append(beak)

    return s3d.assembly("decor_figurine_ceramic_owl", *parts)
