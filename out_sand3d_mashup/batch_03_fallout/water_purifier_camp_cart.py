"""Compact wheeled scavenger camp water-filter cart (1120x740x1340mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#6E4A36")
TRIM = ("painted_metal", "#464C50")
STEEL = ("steel", "#2E3238")
GLASS = ("glass", "#D8F4FA")
WATER = ("light", "#58E4FF")
COPPER = ("copper", "#B86E3C")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("skid_frame", 1120, 740, 120), *STEEL), z=0))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("filter_drum_1", 460, 1020), *MAIN), x=-334, z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_cap_1", 480, 70), *TRIM), x=-334, z=1140))
        parts.append(s3d.at(s3d.material(s3d.cylinder("filter_drum_2", 460, 1020), *MAIN), x=0, z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_cap_2", 480, 70), *TRIM), x=0, z=1140))
        parts.append(s3d.at(s3d.material(s3d.cylinder("filter_drum_3", 460, 1020), *MAIN), x=333, z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_cap_3", 480, 70), *TRIM), x=333, z=1140))
        parts.append(s3d.at(s3d.material(s3d.cylinder("header_pipe", 84, 784), *COPPER), x=-392, z=1240, ry=90))
    return s3d.assembly("water_purifier_camp_cart", *parts)
