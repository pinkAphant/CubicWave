"""Heavy HQM armored combination safe locker with spoked vault wheel 860x740x1520 mm."""
import sand3d as s3d

BODY = ("steel", "#383D43")
DOOR = ("brushed_steel", "#5C646C")
WHEEL = ("chrome", "#C2CAD2")
LED = ("light", "#34E860")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("safe_body", 860, 740, 1520), *BODY), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("vault_door", 740, 64, 1380), *DOOR), y=-394, z=70))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.torus("spin_wheel", 260, 28), *WHEEL), x=60, y=-450, z=760, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("keypad_led", 44, 18, 28), *LED), x=-160, y=-430, z=980))
    return s3d.assembly("locker_armored_safe", *parts)
