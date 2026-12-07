"""Metal window frame with reinforced ballistic glass and steel bars 2600x280x2600 mm."""
import sand3d as s3d

WALL = ("painted_metal", "#4C565E")
FRAME = ("steel", "#383D42")
GLASS = ("glass", "#C8E4EC")
BAR = ("brushed_steel", "#707880")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("wall_lower", 2600, 220, 1020), *WALL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("wall_upper", 2600, 220, 580), *WALL), z=2020))
    parts.append(s3d.at(s3d.material(s3d.box("wall_left", 650, 220, 1000), *WALL), x=-975, z=1020))
    parts.append(s3d.at(s3d.material(s3d.box("wall_right", 650, 220, 1000), *WALL), x=975, z=1020))
    parts.append(s3d.at(s3d.material(s3d.box("win_glass", 1280, 32, 980), *GLASS), z=1030))
    for bx in (-420, -140, 140, 420):
        parts.append(s3d.at(s3d.material(s3d.box(f"win_bar_{bx}", 36, 54, 980), *BAR), x=bx, y=-40, z=1030))
    return s3d.assembly("wall_reinforced_window", *parts)
