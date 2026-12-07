"""Pocketable square pod vape with translucent e-liquid window and duckbill tip (46x18x82 mm)."""
import sand3d as s3d

BODY = ("aluminium", "#2E7D6B")
POD = ("glass", "#3A3E46")
TIP = ("plastic", "#1E2024")
LED = ("light", "#FFFFFF")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("pod_shell", 44, 16, 62), *BODY), 4),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("pod_cartridge", 36, 14, 18), *POD), 2), z=54),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("duckbill_tip", 24, 10, 14), *TIP), 2), z=70),
        s3d.at(s3d.material(s3d.box("pod_led", 4, 4, 8), *LED), y=-8, z=28),
    ]
    return s3d.assembly("smoke_vape_pod_square", *parts)
