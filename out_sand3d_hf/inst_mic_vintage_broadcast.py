"""Vintage 1950s ribbed chrome bullet vocal microphone on a straight floor stand."""
import sand3d as s3d

BASE_METAL = ("painted_metal", "#24272B")
CHROME = ("chrome", "#D8DDE3")
FABRIC = ("fabric", "#22252A")


def build():
    parts = []

    with s3d.facets(12):
        base_rim = s3d.at(
            s3d.material(s3d.cylinder("cast_base_rim", 300, 18), *BASE_METAL),
            x=0,
            y=0,
            z=0,
        )
    with s3d.facets(8):
        base_dome = s3d.at(
            s3d.material(s3d.dome("cast_base_dome", 260, 44), *BASE_METAL),
            x=0,
            y=0,
            z=18,
        )
        collar = s3d.at(
            s3d.material(s3d.cylinder("base_collar", 44, 48), *CHROME),
            x=0,
            y=0,
            z=62,
        )
        pole = s3d.at(
            s3d.material(s3d.cylinder("chrome_pole", 24, 1210), *CHROME),
            x=0,
            y=0,
            z=110,
        )
        parts.extend([base_rim, base_dome, collar, pole])

    yoke_base = s3d.at(
        s3d.material(s3d.box("swivel_yoke_base", 92, 24, 18), *CHROME),
        x=0,
        y=0,
        z=1320,
    )
    parts.append(yoke_base)
    for sx in (-1, 1):
        yoke_arm = s3d.at(
            s3d.material(s3d.box(f"swivel_yoke_arm_{sx}", 14, 24, 68), *CHROME),
            x=sx * 39,
            y=0,
            z=1338,
        )
        parts.append(yoke_arm)

    with s3d.facets(8):
        liner = s3d.at(
            s3d.material(
                s3d.revolve(
                    "acoustic_liner",
                    s3d.poly([(0, 0), (24, 0), (30, 35), (28, 82), (16, 108), (0, 114)]),
                ),
                *FABRIC,
            ),
            x=0,
            y=0,
            z=1352,
        )
        parts.append(liner)

        for i, (rz, rd, rh) in enumerate(
            ((1346, 54, 18), (1376, 70, 14), (1404, 76, 14), (1432, 68, 16))
        ):
            rib = s3d.at(
                s3d.material(s3d.cylinder(f"bullet_rib_{i}", rd, rh), *CHROME),
                x=0,
                y=0,
                z=rz,
            )
            parts.append(rib)

        crown = s3d.at(
            s3d.material(s3d.dome("bullet_crown", 52, 22), *CHROME),
            x=0,
            y=0,
            z=1458,
        )
        parts.append(crown)

    return s3d.assembly("inst_mic_vintage_broadcast", *parts)
