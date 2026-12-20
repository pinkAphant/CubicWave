"""Traditional Scandinavian straw Yule goat (Julbock) seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#D9A05B")
RIBBON = ("velvet", "#C92A2A")


def build():
    parts = []
    with s3d.facets(8):
        # 4 stubby oak straw legs at z=0..110
        for sx in (-1, 1):
            for sy in (-1, 1):
                leg = s3d.at(
                    s3d.material(s3d.cylinder(f"straw_leg_{sx}_{sy}", 46, 110), *OAK),
                    x=sx * 62,
                    y=sy * 42,
                    z=0,
                )
                parts.append(leg)

        # Bundled oak straw body (220 x 130 x 150 at z=90..240)
        body = s3d.at(
            s3d.material(s3d.box("straw_body", 220, 130, 150), *OAK),
            x=-20,
            z=90,
        )
        parts.append(body)

        # Neck & head (110 x 90 x 110 at z=220..330)
        neck = s3d.at(
            s3d.material(s3d.box("straw_neck", 90, 90, 110), *OAK),
            x=80,
            z=220,
        )
        parts.append(neck)

        # Swept oak horns reaching z=420
        for sy in (-1, 1):
            horn = s3d.at(
                s3d.material(s3d.cylinder(f"swept_horn_{sy}", 24, 120), *OAK),
                x=80,
                y=sy * 34,
                z=300,
                rx=sy * 25,
            )
            parts.append(horn)

        # Oak tail at -X
        tail = s3d.at(
            s3d.material(s3d.cone("straw_tail", 48, 70, d2=16), *OAK),
            x=-130,
            z=200,
            ry=-45,
        )
        parts.append(tail)

        # Crimson velvet ribbon bands around body and neck
        band_body = s3d.at(
            s3d.material(s3d.box("velvet_body_band", 36, 140, 160), *RIBBON),
            x=-20,
            z=85,
        )
        band_neck = s3d.at(
            s3d.material(s3d.box("velvet_neck_band", 96, 96, 24), *RIBBON),
            x=80,
            z=260,
        )
        parts.extend([band_body, band_neck])

    return s3d.assembly("xmas_yule_goat_straw_julbock", *parts)
