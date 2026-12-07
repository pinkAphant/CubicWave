"""Chunky faceted marshmallow oval friendly shark squishy plushie."""
import sand3d as s3d

SLATE_BLUE = ("velvet", "#6B8FA8")
WHITE = ("velvet", "#F4F6F8")
BLACK = ("plastic", "#1E2025")


def build():
    parts = []
    # Slate-blue plump 12-gon egg body seated at z=0
    with s3d.facets(12):
        r0 = s3d.at(s3d.ellipse(174, 158), z=0)
        r1 = s3d.at(s3d.ellipse(224, 206), z=88)
        r2 = s3d.at(s3d.ellipse(186, 174), z=174)
        r3 = s3d.at(s3d.ellipse(98, 92), z=218)
        body = s3d.material(s3d.loft("shark_oval_body", r0, r1, r2, r3), *SLATE_BLUE)
        parts.append(body)

    with s3d.facets(8):
        # White belly patch
        belly = s3d.at(
            s3d.material(s3d.sphere("shark_white_belly", 132), *WHITE),
            y=-40,
            z=30,
        )
        parts.append(belly)

        # Twin chubby side pectoral flippers (width 260 mm)
        for side, sx in [("left", -110), ("right", 110)]:
            flipper = s3d.at(
                s3d.material(s3d.sphere(f"shark_flipper_{side}", 40), *SLATE_BLUE),
                x=sx,
                y=-10,
                z=80,
            )
            parts.append(flipper)

    # Curved wedge dorsal fin on crown reaching z=260
    dorsal_fin = s3d.at(
        s3d.material(s3d.wedge("shark_dorsal_fin", 26, 62, 56), *SLATE_BLUE),
        y=6,
        z=204,
    )
    # Stubby rear tail fin at +Y (total Y=230 mm, above z=0)
    tail_fin = s3d.at(
        s3d.material(s3d.wedge("shark_tail_fin", 24, 46, 68), *SLATE_BLUE),
        y=102,
        z=74,
        rx=180,
    )
    parts.extend([dorsal_fin, tail_fin])

    # Cute jagged white toothy grin band + bead eyes
    grin = s3d.at(
        s3d.material(s3d.box("shark_toothy_grin", 74, 14, 16), *WHITE),
        y=-96,
        z=132,
    )
    parts.append(grin)
    with s3d.facets(6):
        for side, sx in [("left", -42), ("right", 42)]:
            eye = s3d.at(
                s3d.material(s3d.sphere(f"shark_eye_{side}", 18), *BLACK),
                x=sx,
                y=-80,
                z=162,
            )
            parts.append(eye)

    return s3d.assembly("plush_squish_shark", *parts)
