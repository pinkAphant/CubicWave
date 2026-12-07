"""Rolled-edge anodized metal rolling tray with resting herb grinder (270x170x48 mm)."""
import sand3d as s3d

TRAY = ("painted_metal", "#2E5B4E")
RIM = ("brass", "#E0B43E")
GRINDER = ("aluminium", "#C8D0D8")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("tray_deck", 264, 164, 8), *TRAY), 3),
        s3d.at(s3d.material(s3d.box("rim_f", 264, 10, 18), *RIM), y=-77, z=6),
        s3d.at(s3d.material(s3d.box("rim_b", 264, 10, 18), *RIM), y=77, z=6),
        s3d.at(s3d.material(s3d.box("rim_l", 10, 144, 18), *RIM), x=-127, z=6),
        s3d.at(s3d.material(s3d.box("rim_r", 10, 144, 18), *RIM), x=127, z=6),
    ]
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("mini_grinder", 52, 36), *GRINDER), x=68, y=-18, z=8))
    return s3d.assembly("smoke_rolling_tray_metal", *parts)
