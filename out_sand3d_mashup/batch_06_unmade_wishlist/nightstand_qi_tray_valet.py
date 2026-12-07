"""Walnut nightstand valet tray with integrated Qi charging pad and watch groove (240x160x26 mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3820")
LEATHER = ("leather", "#2E2A28")
PAD = ("fabric", "#3B3F46")
LED = ("light", "#45E08C")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("valet_tray_body", 240, 160, 22), *WALNUT), 4),
        s3d.at(s3d.material(s3d.box("tray_rim_f", 240, 14, 10), *WALNUT), y=-73, z=16),
        s3d.at(s3d.material(s3d.box("tray_rim_b", 240, 14, 10), *WALNUT), y=73, z=16),
        s3d.at(s3d.material(s3d.box("tray_rim_l", 14, 132, 10), *WALNUT), x=-113, z=16),
        s3d.at(s3d.material(s3d.box("tray_rim_r", 14, 132, 10), *WALNUT), x=113, z=16),
        s3d.at(s3d.material(s3d.box("catchall_liner", 104, 124, 4), *LEATHER), x=54, z=22),
    ]
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("qi_disc", 96, 6), *PAD), x=-54, z=22))
        parts.append(s3d.at(s3d.material(s3d.sphere("qi_led", 6), *LED), x=-54, y=-54, z=22))
    return s3d.assembly("nightstand_qi_tray_valet", *parts)
