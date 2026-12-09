"""Towable single-axle Hollywood searchlight trailer with 900 mm chrome beacon."""
import sand3d as s3d

PAINTED_METAL = ("painted_metal", "#20242A")
CHROME = ("chrome", "#D8DEE6")
BEACON_LIGHT = ("light", "#FFF8D8")
TIRE = ("rubber", "#181B20")

WIDTH = 1950
DEPTH = 1350
HEIGHT = 2250


def build():
    parts = []
    # Single-axle trailer chassis (z=180..260)
    chassis = s3d.at(s3d.material(s3d.box("trailer_chassis", 1200, 1350, 80), *PAINTED_METAL), x=0, y=0, z=180)
    parts.append(chassis)

    # Two trailer wheels (900 dia -> z=0..900)
    with s3d.facets(12):
        for side, wx in [("left", -660), ("right", 660)]:
            wheel = s3d.at(
                s3d.material(s3d.cylinder(f"trailer_wheel_{side}", 900, 120), *TIRE),
                x=wx, y=0, z=450, ry=90,
            )
            parts.append(wheel)

    # Central tow A-frame tongue reaching y=-1350
    tongue = s3d.at(s3d.material(s3d.box("tow_tongue", 80, 750, 80), *PAINTED_METAL), x=0, y=-900, z=180)
    parts.append(tongue)

    # Central pedestal column (z=260..1350)
    pedestal = s3d.at(s3d.material(s3d.box("searchlight_pedestal", 220, 220, 1090), *PAINTED_METAL), x=0, y=0, z=260)
    parts.append(pedestal)

    # 900 mm chrome drum beacon (z=1350..2250)
    with s3d.facets(12):
        beacon_drum = s3d.at(
            s3d.material(s3d.cylinder("chrome_beacon_drum", 900, 900), *CHROME),
            x=0, y=0, z=1350,
        )
        parts.append(beacon_drum)

        # Glowing light core visible at top
        beacon_core = s3d.at(
            s3d.material(s3d.cylinder("beacon_light_core", 760, 120), *BEACON_LIGHT),
            x=0, y=0, z=2130,
        )
        parts.append(beacon_core)

    return s3d.assembly("ev_red_carpet_premiere_searchlight", *parts)
