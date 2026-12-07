"""Chunky faceted marshmallow oval mint-green frog squishy plushie."""
import sand3d as s3d

MINT = ("velvet", "#7EC489")
CREAM = ("velvet", "#F1EFE3")
CHEEK = ("velvet", "#F09CA8")
BLACK = ("plastic", "#1E2025")


def build():
    parts = []
    # Plump flat-bottomed 12-gon mint egg body at z=0
    with s3d.facets(12):
        r0 = s3d.at(s3d.ellipse(180, 166), z=0)
        r1 = s3d.at(s3d.ellipse(240, 220), z=88)
        r2 = s3d.at(s3d.ellipse(196, 180), z=176)
        r3 = s3d.at(s3d.ellipse(110, 102), z=214)
        body = s3d.material(s3d.loft("squish_frog_body", r0, r1, r2, r3), *MINT)
        parts.append(body)

    with s3d.facets(8):
        # Cream rounded front belly patch
        belly = s3d.at(
            s3d.material(s3d.sphere("squish_frog_belly", 136), *CREAM),
            y=-42,
            z=32,
        )
        parts.append(belly)

        # Twin large bulging eye domes perched atop crown reaching z=250
        for side, sx in [("left", -58), ("right", 58)]:
            eye_dome = s3d.at(
                s3d.material(s3d.sphere(f"squish_frog_eye_dome_{side}", 64), *MINT),
                x=sx,
                y=-14,
                z=186,
            )
            parts.append(eye_dome)

    with s3d.facets(6):
        # Glossy black pupils & rosy pink cheek discs
        for side, sx in [("left", -58), ("right", 58)]:
            pupil = s3d.at(
                s3d.material(s3d.sphere(f"squish_frog_pupil_{side}", 24), *BLACK),
                x=sx,
                y=-42,
                z=206,
            )
            cheek = s3d.at(
                s3d.material(s3d.cylinder(f"squish_frog_cheek_{side}", 30, 10), *CHEEK),
                x=sx,
                y=-86,
                z=144,
                rx=90,
            )
            parts.extend([pupil, cheek])

    # Wide smiling ridge
    smile = s3d.at(
        s3d.material(s3d.box("squish_frog_smile", 56, 10, 10), *BLACK),
        y=-96,
        z=156,
    )
    parts.append(smile)

    return s3d.assembly("plush_squish_frog", *parts)
