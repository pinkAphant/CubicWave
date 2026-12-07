"""Triple-drum charcoal-bed wasteland filtration skid (2120x960x1680mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#5A6258")
TRIM = ("painted_metal", "#B86E38")
STEEL = ("steel", "#2E3238")
GLASS = ("glass", "#D8F4FA")
WATER = ("light", "#58F0FF")
COPPER = ("copper", "#B86E3C")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("skid_frame", 2120, 960, 120), *STEEL), z=0))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("filter_drum_1", 460, 1360), *MAIN), x=-667, z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_cap_1", 480, 70), *TRIM), x=-667, z=1480))
        parts.append(s3d.at(s3d.material(s3d.cylinder("filter_drum_2", 460, 1360), *MAIN), x=0, z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_cap_2", 480, 70), *TRIM), x=0, z=1480))
        parts.append(s3d.at(s3d.material(s3d.cylinder("filter_drum_3", 460, 1360), *MAIN), x=666, z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_cap_3", 480, 70), *TRIM), x=666, z=1480))
        parts.append(s3d.at(s3d.material(s3d.cylinder("header_pipe", 84, 1484), *COPPER), x=-742, z=1580, ry=90))
    return s3d.assembly("water_purifier_triple_charcoal", *parts)
