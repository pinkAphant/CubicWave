"""Reinforced metal shopfront wall with ballistic glass window and trade tray 1860x360x2200 mm."""
import sand3d as s3d

STEEL = ("painted_metal", "#4A545C")
FRAME = ("steel", "#363B40")
GLASS = ("glass", "#CFE8EE")
TRAY = ("brushed_steel", "#7E868E")
LED = ("light", "#FFD24C")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("threshold", 1860, 360, 48), *FRAME), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("jamb_l", 110, 360, 2152), *FRAME), x=-875, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("jamb_r", 110, 360, 2152), *FRAME), x=875, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("lintel", 1860, 360, 130), *FRAME), z=2070))
    parts.append(s3d.at(s3d.material(s3d.box("lower_wall", 1624, 120, 960), *STEEL), z=48))
    parts.append(s3d.at(s3d.material(s3d.box("counter_shelf", 1664, 360, 48), *TRAY), z=1008))
    parts.append(s3d.at(s3d.material(s3d.box("glass_pane", 1584, 28, 920), *GLASS), z=1056))
    parts.append(s3d.at(s3d.material(s3d.box("trade_box", 360, 260, 120), *TRAY), x=0, y=-40, z=1056))
    parts.append(s3d.at(s3d.material(s3d.box("mullion_l", 36, 44, 920), *FRAME), x=-320, z=1056))
    parts.append(s3d.at(s3d.material(s3d.box("mullion_r", 36, 44, 920), *FRAME), x=320, z=1056))
    parts.append(s3d.at(s3d.material(s3d.box("shop_sign_led", 620, 26, 70), *LED), y=-192, z=2090))
    return s3d.assembly("door_shopfront_glass", *parts)
