"""Chunky faceted marshmallow oval bumblebee squishy plushie with stripes and wings."""
import sand3d as s3d

YELLOW = ("velvet", "#F2C94C")
CHARCOAL = ("velvet", "#2E3036")
WHITE = ("velvet", "#F4F6FA")
BLACK = ("plastic", "#1E2025")


def build():
    parts = []
    # Plump 12-gon egg body striped horizontally in yellow and charcoal
    with s3d.facets(12):
        s0 = s3d.at(s3d.ellipse(166, 154), z=0)
        s1 = s3d.at(s3d.ellipse(208, 194), z=56)
        band_bot = s3d.material(s3d.loft("bee_band_yellow_bot", s0, s1), *YELLOW)

        s1b = s3d.at(s3d.ellipse(208, 194), z=56)
        s2 = s3d.at(s3d.ellipse(222, 220), z=104)
        band_mid1 = s3d.material(s3d.loft("bee_band_charcoal_1", s1b, s2), *CHARCOAL)

        s2b = s3d.at(s3d.ellipse(222, 220), z=104)
        s3 = s3d.at(s3d.ellipse(204, 194), z=152)
        band_mid2 = s3d.material(s3d.loft("bee_band_yellow_top", s2b, s3), *YELLOW)

        s3b = s3d.at(s3d.ellipse(204, 190), z=152)
        s4 = s3d.at(s3d.ellipse(162, 150), z=190)
        band_top1 = s3d.material(s3d.loft("bee_band_charcoal_2", s3b, s4), *CHARCOAL)

        s4b = s3d.at(s3d.ellipse(162, 150), z=190)
        s5 = s3d.at(s3d.ellipse(92, 86), z=218)
        crown = s3d.material(s3d.loft("bee_crown_yellow", s4b, s5), *YELLOW)

        parts.extend([band_bot, band_mid1, band_mid2, band_top1, crown])

    with s3d.facets(8):
        # Tiny white velvet side wing ovals (width 250 mm)
        for side, sx in [("left", -107), ("right", 107)]:
            wing = s3d.at(
                s3d.material(s3d.sphere(f"bee_wing_{side}", 36), *WHITE),
                x=sx,
                y=14,
                z=114,
            )
            parts.append(wing)

        # Twin stubby black antennae bulbs reaching z=240
        for side, sx in [("left", -34), ("right", 34)]:
            ant = s3d.at(
                s3d.material(s3d.sphere(f"bee_antenna_{side}", 26), *CHARCOAL),
                x=sx,
                y=-14,
                z=214,
            )
            parts.append(ant)

    with s3d.facets(6):
        for side, sx in [("left", -36), ("right", 36)]:
            eye = s3d.at(
                s3d.material(s3d.sphere(f"bee_eye_{side}", 18), *BLACK),
                x=sx,
                y=-88,
                z=148,
            )
            parts.append(eye)

    return s3d.assembly("plush_squish_bee", *parts)
