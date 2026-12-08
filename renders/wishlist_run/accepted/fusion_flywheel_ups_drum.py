"""Kinetic flywheel energy-storage containment drum."""
import sand3d as s3d

STEEL = ("steel", "#383C42")
COPPER = ("copper", "#C67B48")
GREEN = ("light", "#44DD66")


def build():
    parts = []
    with s3d.facets(20):
        for sx in (-1, 1):
            for sy in (-1, 1):
                parts.append(s3d.at(s3d.material(s3d.box(f"shock_foot_{sx}_{sy}", 120, 120, 80), *STEEL), x=sx * 280, y=sy * 280, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("vacuum_bell", 840, 760), *STEEL), z=80))
        parts.append(s3d.at(s3d.material(s3d.cylinder("motor_head", 420, 280), *COPPER), z=840))
        parts.append(s3d.at(s3d.material(s3d.box("rpm_indicator", 120, 40, 80), *GREEN), y=-420, z=420))
    return s3d.assembly("fusion_flywheel_ups_drum", *parts)
