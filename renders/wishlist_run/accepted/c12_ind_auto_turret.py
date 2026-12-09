"""Rust C12 industrial skin auto turret seated at z=0: safety orange and dark slate automated sentry turret on tripod legs with twin-barrel housing and sensor dome."""
import sand3d as s3d

ORANGE = ("painted_metal", "#F06418")
SLATE = ("painted_metal", "#2F353B")
STEEL = ("steel", "#343A40")
LENS = ("light", "#FF3B30")


def build():
    parts = []
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-260, -260), (260, -260), (0, 260))):
            parts.append(s3d.at(s3d.material(s3d.cylinder("tripod_leg_%d" % i, 44, 420), *STEEL), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("turret_collar", 340, 60), *SLATE), z=400))
        parts.append(s3d.at(s3d.material(s3d.box("turret_body", 420, 420, 340), *ORANGE), z=460))
        parts.append(s3d.at(s3d.material(s3d.box("sensor_dome", 220, 220, 120), *SLATE), z=800))
        parts.append(s3d.at(s3d.material(s3d.sphere("sensor_eye", 110), *LENS), y=-230, z=630))
        for i, sx in enumerate((-130, 130)):
            parts.append(s3d.at(s3d.material(s3d.cylinder("barrel_%d" % i, 56, 420), *STEEL), x=sx, y=-200, z=630, rx=90))
    return s3d.assembly("c12_ind_auto_turret", *parts)
