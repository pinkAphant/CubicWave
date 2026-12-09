"""Rust C12 copper skin auto turret seated at z=0: oxidized copper (#3a8e7e) and hammered bronze (#b87333) automated sentry turret on tripod legs with twin-barrel housing and sensor dome. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

COPPER = ("copper", "#3A8E7E")
BRONZE = ("copper", "#B87333")
STEEL = ("steel", "#34383E")
DARK = ("painted_metal", "#23262A")
SENSOR = ("light", "#FF5A36")

WIDTH = 750
DEPTH = 750
HEIGHT = 1100


def build():
    parts = []
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-260, -220), (260, -220), (0, 280))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tripod_leg_{i}", 48, 420), *STEEL), x=lx, y=ly, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"foot_pad_{i}", 90, 24), *DARK), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("turret_collar", 340, 90), *BRONZE), z=380))
        parts.append(s3d.at(s3d.material(s3d.cylinder("turret_drum", 300, 340), *COPPER), z=470))
        parts.append(s3d.at(s3d.material(s3d.cylinder("sensor_dome", 220, 160), *DARK), z=810))
        parts.append(s3d.at(s3d.material(s3d.sphere("sensor_eye", 110), *SENSOR), y=-120, z=840))
        parts.append(s3d.at(s3d.material(s3d.cylinder("barrel_left", 56, 520), *STEEL), x=-90, y=-120, z=640, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("barrel_right", 56, 520), *STEEL), x=90, y=-120, z=640, rx=90))
        parts.append(s3d.at(s3d.material(s3d.box("ammo_box", 220, 180, 180), *BRONZE), x=220, y=60, z=520))
    return s3d.assembly("c12_copper_auto_turret", *parts)
