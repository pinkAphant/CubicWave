"""Tripod-mounted wasteland field Geiger counter survey stand (680x680x1480mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#D6A826")
TRIM = ("painted_metal", "#282C30")
STEEL = ("steel", "#2A2E34")
CONCRETE = ("concrete", "#787A74")
GLOW = ("light", "#62FF48")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("foot_1", 64, 24), *STEEL), x=0, y=-220, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("leg_1", 36, 1070), *STEEL), x=0, y=-220, z=12, rx=-14, ry=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("foot_2", 64, 24), *STEEL), x=-190, y=130, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("leg_2", 36, 1070), *STEEL), x=-190, y=130, z=12, rx=8, ry=12))
        parts.append(s3d.at(s3d.material(s3d.cylinder("foot_3", 64, 24), *STEEL), x=190, y=130, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("leg_3", 36, 1070), *STEEL), x=190, y=130, z=12, rx=8, ry=-12))
    parts.append(s3d.at(s3d.material(s3d.box("geiger_box", 280, 220, 260), *BODY), z=1040))
    parts.append(s3d.at(s3d.material(s3d.box("dial_face", 200, 18, 140), *GLOW), y=-112, z=1100))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("sensor_wand", 44, 220), *TRIM), x=170, z=1180))
    return s3d.assembly("geiger_stand_tripod_field", *parts)
