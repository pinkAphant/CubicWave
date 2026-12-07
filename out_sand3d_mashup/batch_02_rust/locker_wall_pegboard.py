"""Freestanding steel weapon pegboard stand with lower ammo bin 1360x540x1880 mm."""
import sand3d as s3d

FRAME = ("steel", "#3A3F45")
PEG = ("painted_metal", "#525C64")
BIN = ("painted_metal", "#4C5E48")
HOOK = ("chrome", "#B4BCC4")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("ammo_bin", 1360, 540, 480), *BIN), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("post_l", 64, 64, 1400), *FRAME), x=-640, y=230, z=480))
    parts.append(s3d.at(s3d.material(s3d.box("post_r", 64, 64, 1400), *FRAME), x=640, y=230, z=480))
    parts.append(s3d.at(s3d.material(s3d.box("pegboard", 1300, 34, 1320), *PEG), y=230, z=540))
    for hx in (-420, -140, 140, 420):
        parts.append(s3d.at(s3d.material(s3d.box(f"hook_{hx}", 24, 120, 24), *HOOK), x=hx, y=180, z=1240))
    return s3d.assembly("locker_wall_pegboard", *parts)
