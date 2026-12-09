"""Rust C12 bone skin locker seated at z=0: bleached bone and dried leather triple-bay gear locker."""
import sand3d as s3d

BONE = ("painted_metal", "#D9D2C5")
LEATHER = ("leather", "#5A3825")
STEEL = ("steel", "#34383E")
BRASS = ("brass", "#C49A42")


def build():
    parts = []
    # Triple-bay locker carcass (1080 x 480 x 1920 at y=+100)
    parts.append(s3d.at(s3d.material(s3d.box("locker_back", 1080, 32, 1920), *BONE), y=324, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("locker_side_l", 32, 480, 1920), *BONE), x=-524, y=100, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("locker_side_r", 32, 480, 1920), *BONE), x=524, y=100, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("locker_top", 1080, 480, 32), *BONE), y=100, z=1888))
    parts.append(s3d.at(s3d.material(s3d.box("locker_bot", 1080, 480, 60), *STEEL), y=100, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("locker_div_1", 24, 440, 1828), *BONE), x=-180, y=100, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("locker_div_2", 24, 440, 1828), *BONE), x=180, y=100, z=60))

    # Three leather-strapped doors with louvered vents and brass padlock clasps
    for dx in (-356, 0, 356):
        parts.append(s3d.at(s3d.material(s3d.box(f"door_{dx}", 340, 24, 1820), *BONE), x=dx, y=-148, z=64))
        parts.append(s3d.at(s3d.material(s3d.box(f"strap_{dx}", 340, 16, 48), *LEATHER), x=dx, y=-164, z=1420))
        parts.append(s3d.at(s3d.material(s3d.box(f"clasp_{dx}", 44, 24, 64), *BRASS), x=dx + 120, y=-168, z=960))
        for vz in (1520, 1580, 1640):
            parts.append(s3d.at(s3d.material(s3d.box(f"vent_{dx}_{vz}", 220, 16, 20), *STEEL), x=dx, y=-162, z=vz))

    return s3d.assembly("c12_bone_locker", *parts)
