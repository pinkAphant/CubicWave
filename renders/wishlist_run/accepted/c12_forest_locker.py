"""Rust C12 forest skin locker seated at z=0: olive drab and dark oak triple-bay gear locker."""
import sand3d as s3d

OLIVE = ("painted_metal", "#4B5D36")
OAK = ("oak", "#5C3A21")
STEEL = ("brushed_steel", "#9AA0A6")
LOCK = ("painted_metal", "#2A2E33")


def build():
    parts = []
    # Triple-bay locker carcass (1080 x 480 x 1880 at z=0)
    parts.append(s3d.at(s3d.material(s3d.box("locker_back", 1080, 32, 1880), *OLIVE), y=224, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("locker_side_l", 32, 480, 1880), *OLIVE), x=-524, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("locker_side_r", 32, 480, 1880), *OLIVE), x=524, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("locker_top", 1080, 480, 36), *OAK), z=1844))
    parts.append(s3d.at(s3d.material(s3d.box("locker_bot", 1080, 480, 48), *OAK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("locker_div_1", 24, 440, 1796), *OLIVE), x=-180, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("locker_div_2", 24, 440, 1796), *OLIVE), x=180, z=48))

    # Three oak doors with louvered vent slats and padlock clasps
    for i, dx in enumerate((-360, 0, 360)):
        parts.append(s3d.at(s3d.material(s3d.box(f"locker_door_{i}", 340, 24, 1780), *OAK), x=dx, y=-228, z=56))
        for v_idx in range(4):
            vz = 1520 - v_idx * 44
            parts.append(s3d.at(s3d.material(s3d.box(f"louver_{i}_{v_idx}", 240, 16, 18), *LOCK), x=dx, y=-242, z=vz))
        parts.append(s3d.at(s3d.material(s3d.box(f"clasp_{i}", 44, 24, 90), *STEEL), x=dx + 120, y=-246, z=960))

    return s3d.assembly("c12_forest_locker", *parts)
