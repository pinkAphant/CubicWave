"""Rust C12 industrial skin auto turret seated at z=0: safety orange and dark slate automated sentry turret on tripod legs with twin-barrel housing and sensor dome.

Joints:
- barrel_0: barrel_0 (revolute Z, 0..90 deg)
"""
import sand3d as s3d

ORANGE = ("painted_metal", "#F06418")
SLATE = ("painted_metal", "#2F353B")
STEEL = ("steel", "#4A5058")
EYE = ("light", "#FF3B30")


def _b(name, w, d, h, mat, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat),
                  x=x, y=y, z=z, rx=rx, ry=ry, rz=rz)


def build():
    s3d.facets(8)
    parts = []
    with s3d.facets(8):
        for i in range(3):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tripod_leg_{i}", 44, 560), *STEEL),
                                x=0, y=200, z=280, rx=45, rz=i * 120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tripod_hub", 120, 120), *SLATE), z=480))
        parts.append(s3d.at(s3d.material(s3d.cylinder("turret_ring", 220, 60), *SLATE), z=580))
    parts.append(_b("turret_body", 340, 300, 260, ORANGE, z=640))
    parts.append(_b("turret_crown", 260, 240, 60, SLATE, z=900))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.dome("sensor_dome", 160, 90), *SLATE), z=960))
        parts.append(s3d.at(s3d.material(s3d.sphere("sensor_eye", 60), *EYE), y=-150, z=770))
    parts.append(_b("barrel_0", 56, 56, 560, STEEL, x=110, y=-150, z=770, rx=90))
    parts.append(_b("barrel_1", 56, 56, 560, STEEL, x=-110, y=-150, z=770, rx=90))
    parts.append(_b("ammo_box", 200, 160, 180, SLATE, y=230, z=680))
    return s3d.assembly("c12_ind_auto_turret", *parts)
