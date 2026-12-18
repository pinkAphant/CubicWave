"""Skeletal claw torch streetlamp: stone base, twisted iron shaft, bone claws gripping a flame."""
import sand3d as s3d

ROCK = ("rock", "#525558")
STEEL = ("steel", "#2A2E34")
BONE = ("ceramic", "#DDD6C4")
FLAME = ("light", "#FF5A1E")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.at(s3d.cylinder("stone_base", 380, 120), z=0), *ROCK))
        parts.append(s3d.material(s3d.at(s3d.cylinder("shaft_lower", 90, 900), z=120), *STEEL))
        parts.append(s3d.material(s3d.at(s3d.cylinder("shaft_upper", 70, 820), z=1020), *STEEL))
        parts.append(s3d.material(s3d.at(s3d.cylinder("bowl_neck", 120, 120), z=1620), *STEEL))
        parts.append(s3d.material(s3d.at(s3d.cone("flame_bowl", 150, 130, d2=260), z=1740), *STEEL))
        parts.append(s3d.material(s3d.at(s3d.cone("flame_core", 120, 110, d2=20), z=1840), *FLAME))
        for i in range(5):
            parts.append(s3d.material(s3d.at(s3d.box(f"claw_finger_{i}", 44, 44, 220), x=0, y=-130, z=1600, ry=18, rz=i * 72), *BONE))
    return s3d.assembly("sd_spooky_streetlamp_skeleton_hand_torch", *parts)
