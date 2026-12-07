"""Swivel-clip USB flash drive with brushed aluminum guard and LED tip (64x20x12 mm)."""
import sand3d as s3d

BODY = ("plastic", "#242830")
GUARD = ("aluminium", "#C8D0D8")
PLUG = ("chrome", "#E0E4EA")
LED = ("light", "#38B6FF")


def build():
    parts = [
        s3d.chamfer(s3d.material(s3d.box("usb_body", 42, 18, 10), *BODY), 2),
        s3d.at(s3d.material(s3d.box("usb_plug", 14, 12, 6), *PLUG), x=-26, z=2),
        s3d.at(s3d.chamfer(s3d.material(s3d.box("swivel_guard", 46, 20, 12), *GUARD), 1), x=2, z=0, rz=12),
        s3d.at(s3d.material(s3d.box("usb_led", 4, 6, 4), *LED), x=20, z=4),
    ]
    return s3d.assembly("junk_usb_flash_drive_cap", *parts)
