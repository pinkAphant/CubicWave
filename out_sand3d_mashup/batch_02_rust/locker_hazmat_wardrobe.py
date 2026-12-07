"""Yellow decon hazmat suit steel wardrobe with hanging rail and boot tray 960x620x2020 mm."""
import sand3d as s3d

BODY = ("painted_metal", "#C69828")
STEEL = ("steel", "#383D42")
GLASS = ("glass", "#CDE8EE")
HANDLE = ("chrome", "#B8C0C8")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("plinth", 960, 620, 90), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cab_body", 960, 590, 1930), *BODY), y=15, z=90))
    parts.append(s3d.at(s3d.material(s3d.box("door_l", 460, 36, 1870), *BODY), x=-238, y=-292, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("door_r", 460, 36, 1870), *BODY), x=238, y=-292, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("win_l", 340, 20, 560), *GLASS), x=-238, y=-314, z=1180))
    parts.append(s3d.at(s3d.material(s3d.box("win_r", 340, 20, 560), *GLASS), x=238, y=-314, z=1180))
    return s3d.assembly("locker_hazmat_wardrobe", *parts)
