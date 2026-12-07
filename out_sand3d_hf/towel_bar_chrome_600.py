"""Wall-mounted chrome towel bar with lower hanging rail 640x85x70mm."""
import sand3d as s3d

CHROME = ("chrome", "#D0D7DE")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-290, 290):
            flange = s3d.at(s3d.material(s3d.cylinder(f"wall_flange_{sx}", 60, 18), *CHROME),
                            x=sx, y=42.5, z=42, rx=90)
            standoff = s3d.at(s3d.material(s3d.cylinder(f"standoff_{sx}", 20, 52), *CHROME),
                              x=sx, y=27, z=46, rx=90)
            parts += [flange, standoff]
        # main 600mm rail
        parts.append(s3d.material(s3d.wire(
            "towel_rail", [(-309, -32, 46), (309, -32, 46)], 22), *CHROME))
        # lower hanging rail for a second towel, tied in by drop arms
        for sx in (-250, 250):
            parts.append(s3d.material(s3d.wire(
                f"drop_arm_{sx}", [(sx, -32, 36), (sx, -32, 8)], 16), *CHROME))
        parts.append(s3d.material(s3d.wire(
            "lower_rail", [(-250, -32, 8), (250, -32, 8)], 16), *CHROME))

    return s3d.assembly("towel_bar_chrome_600", *parts)
