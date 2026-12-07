"""Double armored blast doors with twin peep slits and reinforcement bars 1960x280x2280 mm."""
import sand3d as s3d

ARMOR = ("steel", "#353A40")
FRAME = ("steel", "#2C3136")
PLATE = ("brushed_steel", "#586068")
BOLT = ("chrome", "#BCC4CC")
KEYPAD = ("plastic", "#1B1E22")
LED = ("light", "#FF4238")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("threshold", 1960, 280, 48), *FRAME), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("jamb_l", 110, 280, 2232), *FRAME), x=-925, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("jamb_r", 110, 280, 2232), *FRAME), x=925, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("lintel", 1960, 280, 130), *FRAME), z=2150))
    parts.append(s3d.at(s3d.material(s3d.box("leaf_l", 854, 68, 2090), *ARMOR), x=-433, z=52))
    parts.append(s3d.at(s3d.material(s3d.box("leaf_r", 854, 68, 2090), *ARMOR), x=433, z=52))
    parts.append(s3d.at(s3d.material(s3d.box("bar_t_-433", 794, 26, 70), *PLATE), x=-433, y=-42, z=1560))
    parts.append(s3d.at(s3d.material(s3d.box("bar_b_-433", 794, 26, 70), *PLATE), x=-433, y=-42, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("bar_t_433", 794, 26, 70), *PLATE), x=433, y=-42, z=1560))
    parts.append(s3d.at(s3d.material(s3d.box("bar_b_433", 794, 26, 70), *PLATE), x=433, y=-42, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("codelock", 112, 46, 160), *KEYPAD), x=100, y=-52, z=1040))
    parts.append(s3d.at(s3d.material(s3d.box("led_ind", 40, 14, 24), *LED), x=100, y=-76, z=1158))
    return s3d.assembly("door_double_armored_blast", *parts)
