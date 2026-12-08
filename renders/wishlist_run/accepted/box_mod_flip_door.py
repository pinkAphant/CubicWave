"""Hinged-bottom brushed-steel box mod with brass latches, green display, and atomizer."""
import sand3d as s3d

STEEL = ("brushed_steel", "#707880")
BRASS = ("brass", "#C49A40")
GREEN = ("light", "#34E860")
ATOM = ("steel", "#3A3F45")


def build():
    parts = []
    # Main brushed-steel box mod body (42 x 28 x 104 at z=0)
    parts.append(s3d.at(s3d.material(s3d.box("mod_body", 42, 28, 104), *STEEL), z=0))
    # Brass battery latch on -Y side
    parts.append(s3d.at(s3d.material(s3d.box("battery_latch", 16, 10, 24), *BRASS), y=-16, z=36))
    # Green OLED display on +Y side
    parts.append(s3d.at(s3d.material(s3d.box("oled_display", 24, 10, 28), *GREEN), y=16, z=56))
    # Steel atomizer on top
    parts.append(s3d.at(s3d.material(s3d.box("atomizer", 24, 24, 30), *ATOM), z=104))
    return s3d.assembly("box_mod_flip_door", *parts)
