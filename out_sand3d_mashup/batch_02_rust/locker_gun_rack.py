"""Timber-and-steel upright weapon display rack for six rifles 1240x520x1620 mm."""
import sand3d as s3d

WOOD = ("walnut", "#6E4D34")
STEEL = ("steel", "#3C4147")
FELT = ("fabric", "#3A5442")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_box", 1240, 520, 240), *WOOD), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("back_panel", 1240, 56, 1380), *WOOD), y=232, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("butt_rest", 1160, 280, 44), *FELT), y=-40, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("barrel_rest", 1160, 160, 48), *STEEL), y=80, z=1180))
    for gx in (-450, -270, -90, 90, 270, 450):
        parts.append(s3d.at(s3d.material(s3d.box(f"notch_{gx}", 40, 80, 60), *STEEL), x=gx, y=0, z=1180))
    return s3d.assembly("locker_gun_rack", *parts)
