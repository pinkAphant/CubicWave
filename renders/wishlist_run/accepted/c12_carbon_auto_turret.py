"""Woven carbon fiber and anodized red automated sentry turret on tripod legs."""
import sand3d as s3d

CARBON = ("painted_metal", "#1E2024")
RED = ("painted_metal", "#D92B2B")
STEEL = ("steel", "#2D323A")
SENSOR = ("light", "#FF3B30")

WIDTH = 750
DEPTH = 750
HEIGHT = 1100


def build():
    parts = []
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-260, -260), (260, -260), (0, 260))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tripod_leg_{i}", 44, 480), *STEEL), x=lx, y=ly, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"foot_pad_{i}", 90, 24), *CARBON), x=lx, y=ly, z=0))

        parts.append(s3d.at(s3d.material(s3d.cylinder("turret_collar", 340, 80), *RED), z=460))
        parts.append(s3d.at(s3d.material(s3d.cylinder("turret_housing", 300, 340), *CARBON), z=540))
        parts.append(s3d.at(s3d.material(s3d.dome("sensor_dome", 220, 140), *SENSOR), z=880))

        for i, sx in enumerate((-95, 95)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"barrel_{i}", 48, 420), *STEEL), x=sx, y=-120, z=720, rx=90))

    return s3d.assembly("c12_carbon_auto_turret", *parts)
