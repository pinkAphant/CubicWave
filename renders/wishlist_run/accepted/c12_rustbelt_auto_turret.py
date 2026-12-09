"""Rust C12 rustbelt skin auto turret seated at z=0: flaking oxide (#8b3a2b) and galvanized steel (#9aa2a8) automated sentry turret on tripod legs with twin-barrel housing and sensor dome. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

OXIDE = ("painted_metal", "#8B3A2B")
GALV = ("brushed_steel", "#9AA2A8")
DARK = ("steel", "#2A2E33")
SENSOR = ("light", "#FF5A3C")

W, D, H = 750, 750, 1100


def build():
    parts = []
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-280, -280), (280, -280), (0, 300))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"leg_{i}", 44, 560), *DARK), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hub", 260, 120), *OXIDE), z=520))
        parts.append(s3d.at(s3d.material(s3d.cylinder("neck", 120, 160), *DARK), z=640))
        parts.append(s3d.at(s3d.material(s3d.box("housing", 420, 460, 260), *OXIDE), z=800))
        parts.append(s3d.at(s3d.material(s3d.box("galv_plate", 440, 60, 200), *GALV), y=-240, z=830))
        parts.append(s3d.at(s3d.material(s3d.cylinder("sensor_dome", 160, 120), *SENSOR), z=1060))
        for i, bx in enumerate((-110, 110)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"barrel_{i}", 56, 420), *DARK), x=bx, y=-230, z=930, rx=90))
    return s3d.assembly("c12_rustbelt_auto_turret", *parts)
