"""Spherical round-flask glass bubble water pipe seated at z=0."""
import sand3d as s3d

GLASS = ("glass", "#c8e8f2")
GLASS_LIGHT = ("glass", "#e2f4f8")
CHROME = ("chrome", "#b8c0c8")
RUBBER = ("rubber", "#22252a")


def build():
    parts = []
    with s3d.facets(12):
        # Rubber grommet base at z=0
        grommet = s3d.at(
            s3d.material(s3d.cylinder("rubber_grommet", 104, 16), *RUBBER),
            z=0,
        )
        parts.append(grommet)

        # Spherical round-flask glass body (d=156, z=16..172)
        flask = s3d.at(
            s3d.material(s3d.sphere("round_flask_body", 156), *GLASS),
            z=16,
        )
        parts.append(flask)

        # Flared glass neck (z=160..220)
        neck = s3d.at(
            s3d.material(s3d.cone("flared_glass_neck", 56, 60, d2=84), *GLASS_LIGHT),
            z=160,
        )
        parts.append(neck)

        # Angled chrome stem tube rising to z=310
        with s3d.facets(8):
            stem = s3d.at(
                s3d.material(s3d.cylinder("chrome_stem", 18, 160), *CHROME),
                x=24,
                z=150,
                ry=12,
            )
            parts.append(stem)

    return s3d.assembly("bong_round_flask", *parts)
