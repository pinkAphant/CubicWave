"""Rust C12 ivory skin auto turret seated at z=0: aged ivory (#e8e0cf) and walnut (#4e3222) automated sentry turret on tripod legs with twin-barrel housing and sensor dome. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

IVORY = ("painted_metal", "#E8E0CF")
WALNUT = ("walnut", "#4E3222")
STEEL = ("steel", "#34383E")
SENSOR = ("light", "#FF4B3A")

W, D, H = 750, 750, 1100


def build():
    parts = []
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-280, -280), (280, -280), (0, 300))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tripod_leg_{i}", 48, 420), *STEEL), x=lx, y=ly, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"foot_pad_{i}", 90, 20), *WALNUT), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("turret_collar", 340, 60), *WALNUT), z=400))
        parts.append(s3d.at(s3d.material(s3d.cylinder("turret_body", 300, 420), *IVORY), z=460))
        parts.append(s3d.at(s3d.material(s3d.sphere("sensor_dome", 220), *SENSOR), z=880))
        parts.append(s3d.at(s3d.material(s3d.cylinder("barrel_l", 44, 420), *STEEL), x=-90, y=-120, z=680, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("barrel_r", 44, 420), *STEEL), x=90, y=-120, z=680, rx=90))
    return s3d.assembly("c12_ivory_auto_turret", *parts)
