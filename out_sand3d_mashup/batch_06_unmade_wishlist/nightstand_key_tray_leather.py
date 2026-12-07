"""Pinched-corner leather valet tray with car key fob and brass coins (180x180x34 mm)."""
import sand3d as s3d

LEATHER = ("leather", "#6E3820")
BLACK = ("plastic", "#1E2024")
BRASS = ("brass", "#E0B43E")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("valet_base", 176, 176, 8), *LEATHER), 3),
        s3d.at(s3d.material(s3d.box("wall_f", 160, 10, 28), *LEATHER), y=-83, z=6),
        s3d.at(s3d.material(s3d.box("wall_b", 160, 10, 28), *LEATHER), y=83, z=6),
        s3d.at(s3d.material(s3d.box("wall_l", 10, 160, 28), *LEATHER), x=-83, z=6),
        s3d.at(s3d.material(s3d.box("wall_r", 10, 160, 28), *LEATHER), x=83, z=6),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("key_fob", 64, 34, 14), *BLACK), 4), x=-24, y=-12, z=8, rz=18),
    ]
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("coin_1", 24, 3), *BRASS), x=32, y=24, z=8))
        parts.append(s3d.at(s3d.material(s3d.cylinder("coin_2", 20, 3), *BRASS), x=42, y=10, z=11))
    return s3d.assembly("nightstand_key_tray_leather", *parts)
