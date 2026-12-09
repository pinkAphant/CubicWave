"""Airport-style walkthrough metal-detector arch with overhead header and zone LEDs."""
import sand3d as s3d

PLASTIC = ("plastic", "#D4CFC4")
HEADER = ("painted_metal", "#383C42")
LED = ("light", "#44DD66")
RUBBER = ("rubber", "#22252A")

WIDTH = 980
DEPTH = 620
HEIGHT = 2180


def build():
    parts = []
    # Rubber floor mat (980 x 620 x 24)
    mat = s3d.at(s3d.material(s3d.box("floor_mat", WIDTH, DEPTH, 24), *RUBBER), z=0)
    parts.append(mat)

    # Twin side sensor panels (140 x 180 x 2080)
    for side, sx in [("left", -420), ("right", 420)]:
        panel = s3d.at(
            s3d.material(s3d.box(f"sensor_panel_{side}", 140, 180, 2080), *PLASTIC),
            x=sx,
            y=0,
            z=24,
        )
        parts.append(panel)

    # Overhead electronics header (980 x 180 x 76)
    header = s3d.at(
        s3d.material(s3d.box("overhead_header", WIDTH, 180, 76), *HEADER),
        x=0,
        y=0,
        z=2104,
    )
    parts.append(header)

    # Green zone LEDs on sensor panels
    with s3d.facets(10):
        for side, sx in [("left", -420), ("right", 420)]:
            for idx, lz in enumerate((680, 1180, 1680)):
                led = s3d.at(
                    s3d.material(s3d.cylinder(f"zone_led_{side}_{idx}", 24, 14), *LED),
                    x=sx,
                    y=-90,
                    z=lz,
                    rx=90,
                )
                parts.append(led)

    return s3d.assembly("security_walkthrough_arch", *parts)
