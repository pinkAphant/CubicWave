"""Volcanic obsidian and molten orange automated sentry turret on tripod legs."""
import sand3d as s3d

OBSIDIAN = ("rock", "#16161A")
MOLTEN = ("light", "#FF5A1F")
STEEL = ("steel", "#2A2D34")


def build():
    parts = []
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-260, -260), (260, -260), (0, 280))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tripod_leg_{i}", 44, 420), *STEEL), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("turret_collar", 340, 120), *OBSIDIAN), z=400))
        parts.append(s3d.at(s3d.material(s3d.cylinder("molten_ring", 360, 40), *MOLTEN), z=520))
        parts.append(s3d.at(s3d.material(s3d.box("turret_housing", 420, 460, 320), *OBSIDIAN), z=560))
        parts.append(s3d.at(s3d.material(s3d.box("sensor_visor", 320, 40, 80), *MOLTEN), y=-235, z=720))
        parts.append(s3d.at(s3d.material(s3d.cylinder("sensor_dome", 220, 140), *MOLTEN), z=880))
        parts.append(s3d.at(s3d.material(s3d.cylinder("barrel_l", 56, 520), *STEEL), x=-110, y=-220, z=720, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("barrel_r", 56, 520), *STEEL), x=110, y=-220, z=720, rx=90))

    return s3d.assembly("c12_obsidian_auto_turret", *parts)
