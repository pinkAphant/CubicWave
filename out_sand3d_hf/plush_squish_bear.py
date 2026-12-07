"""Chunky faceted marshmallow oval honey-brown bear squishy plushie."""
import sand3d as s3d

HONEY = ("velvet", "#B57C47")
CREAM = ("velvet", "#F2E6D0")
ESPRESSO = ("plastic", "#3A2518")


def build():
    parts = []
    # Plump 12-gon marshmallow egg body seated flat at z=0 (220 x 204 x 244)
    with s3d.facets(12):
        r0 = s3d.at(s3d.ellipse(170, 156), z=0)
        r1 = s3d.at(s3d.ellipse(222, 206), z=96)
        r2 = s3d.at(s3d.ellipse(186, 174), z=190)
        r3 = s3d.at(s3d.ellipse(106, 100), z=242)
        body = s3d.material(s3d.loft("squish_bear_body", r0, r1, r2, r3), *HONEY)
        parts.append(body)

    with s3d.facets(8):
        # Twin semicircular ears atop the head reaching z=260
        for side, sx in [("left", -68), ("right", 68)]:
            ear = s3d.at(
                s3d.material(s3d.sphere(f"squish_bear_ear_{side}", 54), *HONEY),
                x=sx,
                z=206,
            )
            parts.append(ear)

        # Cream belly & snout muzzle oval
        belly = s3d.at(
            s3d.material(s3d.sphere("squish_bear_belly", 134), *CREAM),
            y=-42,
            z=34,
        )
        muzzle = s3d.at(
            s3d.material(s3d.sphere("squish_bear_muzzle", 64), *CREAM),
            y=-78,
            z=136,
        )
        parts.extend([belly, muzzle])

        # Stubby side paw bumps reaching x=+-120 (width 240 mm)
        for side, sx in [("left", -104), ("right", 104)]:
            paw = s3d.at(
                s3d.material(s3d.sphere(f"squish_bear_paw_{side}", 32), *HONEY),
                x=sx,
                y=-14,
                z=90,
            )
            parts.append(paw)

    with s3d.facets(6):
        nose = s3d.at(
            s3d.material(s3d.sphere("squish_bear_nose", 20), *ESPRESSO),
            y=-106,
            z=162,
        )
        parts.append(nose)
        for side, sx in [("left", -32), ("right", 32)]:
            eye = s3d.at(
                s3d.material(s3d.sphere(f"squish_bear_eye_{side}", 18), *ESPRESSO),
                x=sx,
                y=-80,
                z=182,
            )
            parts.append(eye)

    return s3d.assembly("plush_squish_bear", *parts)
