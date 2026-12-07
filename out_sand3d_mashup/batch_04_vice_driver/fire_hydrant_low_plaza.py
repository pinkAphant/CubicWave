"""Low-profile dry-barrel commercial plaza fire hydrant (360x340x740mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#E67E22")
CAP = ("painted_metal", "#CFD6DC")
ACCENT = ("painted_metal", "#B85D14")
STEEL = ("steel", "#2D323A")


def build():
    parts = []
    # Base flange, barrel body, bonnet dome, and operating nut
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("base_flange_1", 340, 64), *BODY))
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_bolt_2", 26, 76), *STEEL), x=-130))
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_bolt_3", 26, 76), *STEEL), x=130))
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_bolt_4", 26, 76), *STEEL), y=-130))
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_bolt_5", 26, 76), *STEEL), y=130))
        parts.append(s3d.at(s3d.material(s3d.cylinder("barrel_6", 240, 460), *BODY), z=64))
        parts.append(s3d.at(s3d.material(s3d.cylinder("upper_flange_7", 290, 48), *ACCENT), z=524))
        parts.append(s3d.at(s3d.material(s3d.dome("bonnet_8", 260, 120), *CAP), z=572))
        parts.append(s3d.at(s3d.material(s3d.cylinder("op_nut_9", 64, 56), *STEEL), z=684))
    # Side hose nozzles and front steamer port
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("side_nozzle_10", 108, 90), *BODY), x=-155, z=376, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("nozzle_cap_11", 118, 30), *CAP), x=-187, z=376, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("side_nozzle_12", 108, 90), *BODY), x=155, z=376, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("nozzle_cap_13", 118, 30), *CAP), x=187, z=376, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("steamer_port_14", 156, 95), *BODY), y=-145, z=346, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("steamer_cap_15", 168, 34), *CAP), y=-185, z=346, rx=90))
    return s3d.assembly("fire_hydrant_low_plaza", *parts)
