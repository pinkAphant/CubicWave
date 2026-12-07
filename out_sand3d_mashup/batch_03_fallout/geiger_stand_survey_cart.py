"""Wheeled heavy military NBC radiation survey cart (780x620x1340mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#4B583E")
TRIM = ("painted_metal", "#2C3028")
STEEL = ("steel", "#2A2E34")
CONCRETE = ("concrete", "#787A74")
GLOW = ("light", "#5CFF68")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_-310_-230", 140, 48), *STEEL), x=-310, y=-230, z=70, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_-310_230", 140, 48), *STEEL), x=-310, y=230, z=70, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_310_-230", 140, 48), *STEEL), x=310, y=-230, z=70, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_310_230", 140, 48), *STEEL), x=310, y=230, z=70, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("cart_chassis", 700, 580, 80), *STEEL), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("instrument_cab", 620, 500, 780), *BODY), z=200))
    parts.append(s3d.at(s3d.material(s3d.box("monitor_face", 340, 20, 220), *GLOW), y=-254, z=640))
    parts.append(s3d.at(s3d.material(s3d.box("push_handle", 660, 36, 36), *TRIM), y=290, z=1040))
    return s3d.assembly("geiger_stand_survey_cart", *parts)
