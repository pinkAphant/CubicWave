"""Stylized low-poly red carpet (VIP tablet kiosk) seated at z=0."""
import sand3d as s3d

ALU = ("aluminium", "#C4CCD4")
SCREEN = ("light", "#40C8FF")
DARK = ("painted_metal", "#23262C")
RED = ("painted_metal", "#C82828")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("kiosk_base", 540, 80), *DARK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("kiosk_column", 180, 1040), *ALU), z=80))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tablet_bezel", 360, 200), *DARK), z=1120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tablet_screen", 320, 210), *SCREEN), z=1115))
        parts.append(s3d.at(s3d.material(s3d.cylinder("badge_printer", 140, 120), *RED), x=160, z=920))
    return s3d.assembly("ev_red_carpet_vip_tablet_kiosk", *parts)
