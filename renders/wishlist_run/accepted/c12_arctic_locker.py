"""Rust C12 arctic skin locker seated at z=0: frost white and ice blue triple-bay gear locker."""
import sand3d as s3d

WHITE = ("painted_metal", "#DCE4EC")
BLUE = ("painted_metal", "#5FA8D3")
DARK = ("steel", "#23282D")
LOCK = ("chrome", "#C8D0D8")


def build():
    parts = []
    # Triple-bay locker carcass (1500 x 500 x 1900 at z=0)
    parts.append(s3d.at(s3d.material(s3d.box("locker_back", 1500, 40, 1900), *WHITE), y=230, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("locker_side_l", 40, 460, 1900), *WHITE), x=-730, y=0, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("locker_side_r", 40, 460, 1900), *WHITE), x=730, y=0, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("locker_top", 1500, 460, 40), *WHITE), y=0, z=1860))
    parts.append(s3d.at(s3d.material(s3d.box("locker_bot", 1500, 460, 60), *DARK), y=0, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("locker_div_1", 30, 420, 1800), *WHITE), x=-250, y=10, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("locker_div_2", 30, 420, 1800), *WHITE), x=250, y=10, z=60))

    # 3 ice-blue doors with louvered vents and padlock clasps
    for i, dx in enumerate((-500, 0, 500)):
        parts.append(s3d.at(s3d.material(s3d.box(f"locker_door_{i}", 460, 30, 1780), *BLUE), x=dx, y=-225, z=70))
        for v_z in (1420, 1480, 1540):
            parts.append(s3d.at(s3d.material(s3d.box(f"louver_{i}_{v_z}", 280, 16, 20), *DARK), x=dx, y=-242, z=v_z))
        parts.append(s3d.at(s3d.material(s3d.box(f"clasp_{i}", 40, 24, 80), *LOCK), x=dx + 170, y=-248, z=960))

    return s3d.assembly("c12_arctic_locker", *parts)
