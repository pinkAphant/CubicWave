"""Twin-valve dockside marine pier fire hydrant with handwheels (460x360x940mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#1E6091")
CAP = ("brass", "#D8A84E")
ACCENT = ("painted_metal", "#F4F6F8")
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
        parts.append(s3d.at(s3d.material(s3d.cylinder("barrel_6", 240, 560), *BODY), z=64))
        parts.append(s3d.at(s3d.material(s3d.cylinder("upper_flange_7", 290, 48), *ACCENT), z=624))
        parts.append(s3d.at(s3d.material(s3d.dome("bonnet_8", 260, 120), *CAP), z=672))
        parts.append(s3d.at(s3d.material(s3d.cylinder("op_nut_9", 64, 56), *STEEL), z=784))
    # Side hose nozzles and front steamer port
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("side_nozzle_10", 108, 90), *BODY), x=-155, z=444, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("nozzle_cap_11", 118, 30), *CAP), x=-187, z=444, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("side_nozzle_12", 108, 90), *BODY), x=155, z=444, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("nozzle_cap_13", 118, 30), *CAP), x=187, z=444, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("steamer_port_14", 156, 95), *BODY), y=-145, z=414, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("steamer_cap_15", 168, 34), *CAP), y=-185, z=414, rx=90))
    # Twin marine valve handwheels
    parts.append(s3d.at(s3d.material(s3d.torus("wheel_16", 130, 22), *CAP), x=-200, z=444, ry=90))
    parts.append(s3d.at(s3d.material(s3d.torus("wheel_17", 130, 22), *CAP), x=200, z=444, ry=90))
    return s3d.assembly("fire_hydrant_marine_twin", *parts)
