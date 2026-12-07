"""Armored steel tactical SWAT wheeled street barricade shield (1600x760x1680mm)."""
import sand3d as s3d

PRI = ("painted_metal", "#242A32")
SEC = ("painted_metal", "#4A525C")
LIGHT = ("light", "#38B6FF")
STEEL = ("steel", "#2D323A")
RUBBER = ("rubber", "#1C1F24")
GLASS = ("glass", "#C8E0EC")


def build():
    parts = []
    # Armored steel wheeled tactical barricade shield with ballistic viewport
    parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_1", 150, 60), *RUBBER), x=-640, y=-280, z=75, ry=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_2", 150, 60), *RUBBER), x=-640, y=280, z=75, ry=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_3", 150, 60), *RUBBER), x=640, y=-280, z=75, ry=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_4", 150, 60), *RUBBER), x=640, y=280, z=75, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("chassis_5", 1560, 680, 90), *STEEL), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("armor_low_6", 1600, 80, 1080), *PRI), y=-220, z=210))
    parts.append(s3d.at(s3d.material(s3d.box("armor_top_7", 1600, 80, 320), *PRI), y=-220, z=1460))
    parts.append(s3d.at(s3d.material(s3d.box("viewport_8", 1120, 60, 200), *GLASS), y=-220, z=1270))
    parts.append(s3d.at(s3d.material(s3d.box("side_wing_9", 80, 480, 1460), *SEC), x=-640, y=40, z=210))
    parts.append(s3d.at(s3d.material(s3d.box("side_wing_10", 80, 480, 1460), *SEC), x=640, y=40, z=210))
    return s3d.assembly("police_barricade_swat_mobile", *parts)
