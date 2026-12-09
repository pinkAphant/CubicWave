"""Rust C12 hazmat skin locker seated at z=0: yellow and charcoal hazard-striped triple-bay metal gear locker with louvered vents and padlock clasps."""
import sand3d as s3d

YELLOW = ("painted_metal", "#E5B822")
CHARCOAL = ("painted_metal", "#2A2D34")
STEEL = ("steel", "#3A3F45")


def build():
    parts = []
    # Triple-bay locker carcass 1500 x 500 x 1900 at z=0
    parts.append(s3d.material(s3d.box("locker_back", 1500, 40, 1900), *CHARCOAL))
    parts.append(s3d.at(s3d.material(s3d.box("locker_side_l", 40, 500, 1900), *CHARCOAL), x=-730, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("locker_side_r", 40, 500, 1900), *CHARCOAL), x=730, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("locker_top", 1500, 500, 40), *CHARCOAL), z=1860))
    parts.append(s3d.at(s3d.material(s3d.box("locker_bottom", 1500, 500, 60), *CHARCOAL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("locker_div_1", 30, 460, 1800), *CHARCOAL), x=-250, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("locker_div_2", 30, 460, 1800), *CHARCOAL), x=250, z=60))

    # Three yellow doors with louvered vents and padlock clasps
    for i, dx in enumerate((-500, 0, 500)):
        parts.append(s3d.at(s3d.material(s3d.box(f"door_{i}", 460, 30, 1780), *YELLOW), x=dx, y=-235, z=70))
        for v in range(4):
            parts.append(s3d.at(s3d.material(s3d.box(f"vent_{i}_{v}", 300, 16, 24), *CHARCOAL), x=dx, y=-252, z=1400 + v * 60))
        parts.append(s3d.at(s3d.material(s3d.box(f"clasp_{i}", 40, 24, 80), *STEEL), x=dx + 160, y=-256, z=900))

    # Hazard stripe band across the front
    parts.append(s3d.at(s3d.material(s3d.box("hazard_band", 1460, 20, 120), *CHARCOAL), y=-260, z=800))

    return s3d.assembly("c12_hazard_locker", *parts)
