"""Pedestrian WALK / DONT-WALK crossing signal pole with push button (460x420x2850mm)."""
import sand3d as s3d

HEAD = ("painted_metal", "#2B3038")
POLE = ("steel", "#8D99AE")
TRIM = ("painted_metal", "#F4B400")
RED = ("light", "#FF2A2A")
AMBER = ("light", "#FFAA00")
GREEN = ("light", "#18E860")
WHITE = ("light", "#F0F8FF")
CONCRETE = ("concrete", "#9AA0A6")


def build():
    parts = []
    # Pedestrian crosswalk signal pole with button box and WALK/DONT-WALK head
    parts.append(s3d.material(s3d.cylinder("base_1", 300, 120), *CONCRETE))
    parts.append(s3d.at(s3d.material(s3d.cylinder("pole_2", 110, 2680), *POLE), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("btn_box_3", 130, 100, 220), *TRIM), y=-90, z=1080))
    parts.append(s3d.at(s3d.material(s3d.cylinder("push_btn_4", 48, 28), *WHITE), y=-146, z=1170, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("ped_head_5", 380, 280, 420), *HEAD), z=2260))
    parts.append(s3d.at(s3d.material(s3d.box("walk_glow_6", 280, 24, 150), *WHITE), y=-144, z=2300))
    parts.append(s3d.at(s3d.material(s3d.box("stop_glow_7", 280, 24, 150), *RED), y=-144, z=2490))
    return s3d.assembly("traffic_signal_ped_crossing", *parts)
