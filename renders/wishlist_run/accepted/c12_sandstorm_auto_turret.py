"""Rust C12 sandstorm skin auto turret seated at z=0: desert tan (#c8b08a) and matte olive (#555d42) automated sentry turret on tripod legs with twin-barrel housing and sensor dome. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

TAN = ("painted_metal", "#C8B08A")
OLIVE = ("painted_metal", "#555D42")
STEEL = ("steel", "#3A3E42")
DARK = ("painted_metal", "#2A2D30")
SENSOR = ("light", "#FF9A3C")


def build():
    parts = []
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-260, -260), (260, -260), (0, 300))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tripod_leg_{i}", 44, 420), *STEEL), x=lx, y=ly, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"foot_pad_{i}", 90, 24), *DARK), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("turntable_ring", 420, 60), *DARK), z=400))
        parts.append(s3d.at(s3d.material(s3d.cylinder("turret_collar", 300, 80), *OLIVE), z=460))
        parts.append(s3d.at(s3d.material(s3d.cylinder("sensor_dome", 220, 160), *TAN), z=540))
        parts.append(s3d.at(s3d.material(s3d.sphere("sensor_eye", 90), *SENSOR), y=-110, z=620))
    parts.append(s3d.at(s3d.material(s3d.box("gun_shroud", 340, 420, 220), *TAN), z=560))
    parts.append(s3d.at(s3d.material(s3d.box("top_cover", 300, 360, 40), *OLIVE), z=780))
    with s3d.facets(8):
        for i, sx in enumerate((-90, 90)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"barrel_{i}", 56, 320), *DARK), x=sx, y=-210, z=670, rx=90))
    return s3d.assembly("c12_sandstorm_auto_turret", *parts)
