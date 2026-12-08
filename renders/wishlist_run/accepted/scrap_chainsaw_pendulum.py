"""Wasteland trip-wire swinging chainsaw trap gantry seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#5C4030")
IRON = ("steel", "#45494E")
ORANGE = ("painted_metal", "#C65A24")
WIRE = ("steel", "#3A3E42")


def build():
    parts = []
    # A-frame timber-and-rebar arch (1250 x 880 x 2150)
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"frame_foot_{sx}", 120, 880, 60), *STEEL), x=sx * 565, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"frame_post_{sx}", 90, 90, 2090), *STEEL), x=sx * 565, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("frame_crossbar", 1250, 90, 90), *STEEL), z=2060))

    # Suspended counterweight pipe + orange chainsaw bar
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("chain_l", 16, 420), *WIRE), x=-220, z=1640))
        parts.append(s3d.at(s3d.material(s3d.cylinder("chain_r", 16, 420), *WIRE), x=220, z=1640))
        parts.append(s3d.at(s3d.material(s3d.cylinder("counterweight_pipe", 140, 620), *IRON), x=-310, z=1500, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("chainsaw_bar", 560, 44, 110), *ORANGE), x=120, z=1460))
    parts.append(s3d.at(s3d.material(s3d.box("chainsaw_handle", 180, 120, 140), *IRON), x=-220, z=1460))

    return s3d.assembly("scrap_chainsaw_pendulum", *parts)
