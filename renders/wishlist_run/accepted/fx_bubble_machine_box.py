"""Party bubble machine with reservoir, wand wheel, and nozzle."""
import sand3d as s3d

BLUE = ("painted_metal", "#2e588c")
ORANGE = ("plastic", "#e8842c")
GLASS = ("glass", "#d8eef4")
BLACK = ("plastic", "#202428")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("machine_foot", 260, 240, 24), *BLUE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("machine_body", 240, 220, 120), *BLUE), z=24))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("front_reservoir", 100, 110), *GLASS), x=-65, y=-65, z=110))
        parts.append(s3d.at(s3d.material(s3d.cylinder("wand_wheel", 120, 24), *ORANGE), x=55, y=-112, z=84, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bubble_nozzle", 36, 76), *BLACK), x=0, y=-100, z=144))
    return s3d.assembly("fx_bubble_machine_box", *parts)
