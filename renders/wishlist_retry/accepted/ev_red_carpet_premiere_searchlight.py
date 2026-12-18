"""Towable single-axle Hollywood searchlight trailer with chrome beacon."""
import sand3d as s3d

WIDTH = 1950
DEPTH = 1350
HEIGHT = 2250

DARK_STEEL = ("painted_metal", "#20242A")
CHROME = ("chrome", "#D8DEE6")
BEACON_LIGHT = ("light", "#FFF8D8")
RUBBER = ("rubber", "#181A1E")


def build():
    parts = []
    # Single-axle trailer chassis (1950 x 1350 x 2250 mm)
    with s3d.facets(12):
        for side, wx in [("left", -825), ("right", 825)]:
            parts.append(
                s3d.at(
                    s3d.material(s3d.cylinder(f"trailer_tire_{side}", 420, 110), *RUBBER),
                    x=wx,
                    y=0,
                    z=210,
                    ry=90,
                )
            )
            parts.append(
                s3d.at(
                    s3d.material(s3d.cylinder(f"trailer_hub_{side}", 180, 124), *CHROME),
                    x=wx - 7 if wx > 0 else wx + 7,
                    y=0,
                    z=210,
                    ry=90,
                )
            )

    parts.append(s3d.at(s3d.material(s3d.box("trailer_axle", 1680, 80, 80), *DARK_STEEL), z=170))
    parts.append(s3d.at(s3d.material(s3d.box("trailer_bed", 1520, 1280, 120), *DARK_STEEL), z=250))
    parts.append(s3d.at(s3d.material(s3d.box("tow_tongue", 120, 520, 90), *DARK_STEEL), y=-820, z=260))
    parts.append(s3d.at(s3d.material(s3d.box("tow_coupler", 140, 140, 120), *CHROME), y=-1070, z=250))

    # Upright searchlight pedestal + chrome drum beacon (top at z=2250)
    parts.append(s3d.at(s3d.material(s3d.box("searchlight_pedestal", 220, 220, 1120), *DARK_STEEL), z=370))
    parts.append(s3d.at(s3d.material(s3d.box("searchlight_yoke", 460, 180, 120), *DARK_STEEL), z=1490))
    with s3d.facets(12):
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("beacon_drum", 900, 340), *CHROME),
                z=1520,
                rx=90,
            )
        )
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("beacon_lens", 780, 40), *BEACON_LIGHT),
                y=-340,
                z=1520,
                rx=90,
            )
        )

    return s3d.assembly("ev_red_carpet_premiere_searchlight", *parts)
