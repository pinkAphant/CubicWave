"""Corner-loaded bass-reflex disco subwoofer cube on casters (640x640x740mm)."""
import sand3d as s3d

CAB = ("painted_metal", "#1B1F24")
TRIM = ("painted_metal", "#E63946")
NEON = ("light", "#38E8FF")
CONE = ("rubber", "#14161A")
STEEL = ("steel", "#2D323A")


def build():
    parts = []
    # Rolling cube bass-reflex subwoofer on four casters
    parts.append(s3d.at(s3d.material(s3d.cylinder("caster_1", 72, 64), *STEEL), x=-240, y=-240))
    parts.append(s3d.at(s3d.material(s3d.cylinder("caster_2", 72, 64), *STEEL), x=-240, y=240))
    parts.append(s3d.at(s3d.material(s3d.cylinder("caster_3", 72, 64), *STEEL), x=240, y=-240))
    parts.append(s3d.at(s3d.material(s3d.cylinder("caster_4", 72, 64), *STEEL), x=240, y=240))
    parts.append(s3d.at(s3d.material(s3d.box("sub_cube_5", 640, 640, 660), *CAB), z=64))
    parts.append(s3d.at(s3d.material(s3d.cylinder("sub_18_6", 440, 28), *CONE), y=-318, z=410, rx=90))
    parts.append(s3d.at(s3d.material(s3d.torus("sub_ring_7", 440, 24), *TRIM), y=-326, z=410, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("port_slot_8", 460, 30, 70), *NEON), y=-322, z=110))
    return s3d.assembly("disco_speaker_corner_sub", *parts)
