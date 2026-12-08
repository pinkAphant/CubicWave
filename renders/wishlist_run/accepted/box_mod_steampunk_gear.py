"""Engraved brass steampunk box mod with copper gear wheels, toggle fire switch, and glass tank."""
import sand3d as s3d

BRASS = ("brass", "#B8903C")
COPPER = ("copper", "#BC7440")
GLASS = ("glass", "#D8EEF4")
STEEL = ("steel", "#3A3F45")


def build():
    parts = []
    # Main brass box mod body (32 x 58 x 96 at z=0)
    parts.append(s3d.at(s3d.material(s3d.box("mod_body", 32, 58, 96), *BRASS), z=0))
    # Engraved side panel recess
    parts.append(s3d.at(s3d.material(s3d.box("engrave_panel", 24, 4, 68), *STEEL), y=-29, z=14))
    # Raised copper decorative gear wheels on side
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("gear_wheel_1", 26, 10), *COPPER), x=-26, y=-12, z=56, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("gear_wheel_2", 20, 10), *COPPER), x=-26, y=14, z=34, ry=90))
    # Toggle fire switch on top
    parts.append(s3d.at(s3d.material(s3d.box("fire_toggle", 10, 14, 10), *STEEL), y=-14, z=96))
    # Clear glass tank + coil head on top
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_glass", 24, 32), *GLASS), y=10, z=96))
        parts.append(s3d.at(s3d.material(s3d.cylinder("coil_head", 20, 10), *COPPER), y=10, z=128))

    return s3d.assembly("box_mod_steampunk_gear", *parts)
