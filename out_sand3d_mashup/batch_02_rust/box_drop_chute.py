"""Wall-mounted armored drop box with angled deposit chute and codelock 720x560x920 mm."""
import sand3d as s3d

BODY = ("painted_metal", "#4C5862")
STEEL = ("steel", "#383D43")
CHUTE = ("brushed_steel", "#707880")
LED = ("light", "#34E860")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("stand_plinth", 720, 560, 240), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("drop_vault", 720, 480, 680), *BODY), y=40, z=240))
    parts.append(s3d.at(s3d.material(s3d.wedge("deposit_chute", 420, 220, 200), *CHUTE), y=-180, z=640))
    parts.append(s3d.at(s3d.material(s3d.box("codelock_pad", 100, 36, 140), *STEEL), x=210, y=-256, z=440))
    parts.append(s3d.at(s3d.material(s3d.box("led_ok", 38, 12, 22), *LED), x=210, y=-276, z=540))
    return s3d.assembly("box_drop_chute", *parts)
