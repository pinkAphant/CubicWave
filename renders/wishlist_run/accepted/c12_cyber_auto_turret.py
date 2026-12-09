"""Rust C12 cyber skin auto turret seated at z=0: electric violet and chrome automated sentry turret on tripod legs with twin-barrel housing and sensor dome."""
import sand3d as s3d

VIOLET = ("painted_metal", "#7B2CBF")
CHROME = ("chrome", "#CFD4DA")
DARK = ("painted_metal", "#23262C")
GLOW = ("light", "#FF3B82")


def build():
    parts = []
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-260, -260), (260, -260), (0, 300))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tripod_leg_{i}", 48, 420), *DARK), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("turret_collar", 420, 80), *CHROME), z=400))
        parts.append(s3d.at(s3d.material(s3d.box("turret_body", 420, 420, 340), *VIOLET), z=480))
        parts.append(s3d.at(s3d.material(s3d.box("sensor_dome", 260, 260, 120), *DARK), z=820))
        parts.append(s3d.at(s3d.material(s3d.box("sensor_eye", 180, 30, 60), *GLOW), y=-215, z=620))
        for i, sx in enumerate((-130, 130)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"barrel_{i}", 56, 420), *CHROME), x=sx, y=-200, z=650, rx=90))
    return s3d.assembly("c12_cyber_auto_turret", *parts)
