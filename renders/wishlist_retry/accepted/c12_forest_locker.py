"""Rust C12 forest skin locker seated at z=0: olive drab and dark oak triple-bay gear locker."""
import sand3d as s3d

OLIVE = ("painted_metal", "#4B5D36")
OAK = ("oak", "#5C3A21")
STEEL = ("brushed_steel", "#9AA0A6")
LOCK = ("painted_metal", "#2A2E33")

W, D, H = 500, 1100, 1950


def build():
    parts = []
    # Triple-bay metal locker carcass (500 x 1080 x 1950)
    carcass = s3d.box("locker_carcass", W, D - 20, H)
    parts.append(s3d.material(carcass, *OLIVE))

    # Three oak door panels with louvered vents and padlock clasps
    for i in range(3):
        dz = 40 + i * 640
        door = s3d.at(s3d.box(f"oak_door_{i}", W - 24, 20, 600), y=-540, z=dz)
        parts.append(s3d.material(door, *OAK))
        for v in range(3):
            vent = s3d.at(s3d.box(f"louver_{i}_{v}", 280, 12, 24), y=-552, z=dz + 380 + v * 56)
            parts.append(s3d.material(vent, *LOCK))
        clasp = s3d.at(s3d.box(f"padlock_{i}", 44, 24, 64), x=180, y=-556, z=dz + 280)
        parts.append(s3d.material(clasp, *STEEL))

    return s3d.assembly("c12_forest_locker", *parts)
