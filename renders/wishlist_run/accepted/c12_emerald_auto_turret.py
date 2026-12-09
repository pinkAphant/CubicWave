"""Rust C12 emerald skin auto turret seated at z=0: deep emerald (#146b3a) and polished brass (#d4a843) automated sentry turret on tripod legs with twin-barrel housing and sensor dome. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

EMERALD = ("painted_metal", "#146B3A")
BRASS = ("brass", "#D4A843")
STEEL = ("steel", "#34383E")
DARK = ("painted_metal", "#202428")

W, D, H = 750, 750, 1100


def build():
    parts = []
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-260, -260), (260, -260), (0, 260))):
            parts.append(s3d.at(s3d.material(s3d.cylinder("tripod_leg_%d" % i, 44, 420), *STEEL), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("turret_base", 420, 120), *DARK), z=400))
        parts.append(s3d.at(s3d.material(s3d.cylinder("turret_collar", 340, 60), *BRASS), z=520))
        parts.append(s3d.at(s3d.material(s3d.cylinder("sensor_dome", 220, 180), *EMERALD), z=920))
        parts.append(s3d.at(s3d.material(s3d.sphere("sensor_eye", 90), *BRASS), y=-110, z=960))
    parts.append(s3d.at(s3d.material(s3d.box("turret_housing", 420, 420, 340), *EMERALD), z=580))
    parts.append(s3d.at(s3d.material(s3d.box("turret_brow", 460, 80, 60), *BRASS), y=-230, z=860))
    with s3d.facets(8):
        for i, sx in enumerate((-110, 110)):
            parts.append(s3d.at(s3d.material(s3d.cylinder("barrel_%d" % i, 56, 420), *STEEL), x=sx, y=-200, z=750, rx=90))
    return s3d.assembly("c12_emerald_auto_turret", *parts)
