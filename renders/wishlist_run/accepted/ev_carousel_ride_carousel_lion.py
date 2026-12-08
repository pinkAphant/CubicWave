"""Stylized low-poly carousel lion ride seated at z=0."""
import sand3d as s3d

GOLD = ("painted_metal", "#D89632")
BRASS = ("brass", "#D8AE42")
CRIMSON = ("fabric", "#B81D24")
MANE_DK = ("painted_metal", "#8C4A1C")
EYE = ("glossy_plastic", "#1E2025")


def build():
    parts = []
    # Striding lion body seated on brass pole at z=0
    with s3d.facets(12):
        pole = s3d.at(s3d.cylinder("lion_brass_pole", 48, 1120), x=0, y=0, z=0)
        parts.append(s3d.material(pole, *BRASS))

        body = s3d.at(s3d.cylinder("lion_body", 340, 620), x=0, y=-280, z=620, rx=90)
        parts.append(s3d.material(body, *GOLD))

        saddle = s3d.at(s3d.box("crimson_saddlecloth", 380, 320, 40), x=0, y=-40, z=760)
        parts.append(s3d.material(saddle, *CRIMSON))

        mane = s3d.at(s3d.cylinder("layered_mane", 420, 180), x=0, y=320, z=820, rx=90)
        parts.append(s3d.material(mane, *MANE_DK))

        head = s3d.at(s3d.box("lion_head", 240, 220, 220), x=0, y=420, z=800)
        parts.append(s3d.material(head, *GOLD))

        snout = s3d.at(s3d.box("lion_snout", 140, 120, 100), x=0, y=560, z=820)
        parts.append(s3d.material(snout, *GOLD))

        for sx in (-1, 1):
            eye = s3d.at(s3d.box(f"lion_eye_{sx}", 36, 36, 36), x=sx * 65, y=530, z=920)
            parts.append(s3d.material(eye, *EYE))

            # Front and rear striding legs
            for ly, tag in ((-220, "rear"), (220, "front")):
                leg = s3d.at(s3d.box(f"lion_leg_{tag}_{sx}", 90, 90, 620), x=sx * 110, y=ly, z=0)
                parts.append(s3d.material(leg, *GOLD))

    return s3d.assembly("ev_carousel_ride_carousel_lion", *parts)
