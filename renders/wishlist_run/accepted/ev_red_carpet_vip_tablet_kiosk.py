"""Stylized low-poly red carpet (VIP tablet kiosk) seated at z=0."""
import sand3d as s3d

ALU = ("aluminium", "#C4CCD4")
DARK = ("painted_metal", "#22262C")
SCREEN = ("light", "#40C8FF")
RED = ("painted_metal", "#C82828")
CHROME = ("chrome", "#D8DEE6")


def build():
    parts = []
    # Weighted base plinth seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("kiosk_base", 540, 540, 60), *DARK), z=0))
    # Main angled check-in totem column
    parts.append(s3d.at(s3d.material(s3d.box("kiosk_column", 320, 260, 1120), *ALU), x=0, y=40, z=60))
    # Red carpet accent side fin
    parts.append(s3d.at(s3d.material(s3d.box("kiosk_red_fin", 40, 220, 960), *RED), x=-180, y=40, z=60))
    # Illuminated guest-list tablet screen
    parts.append(s3d.at(s3d.material(s3d.box("tablet_screen", 260, 24, 340), *SCREEN), x=0, y=-96, z=780))
    # Badge printer slot & chrome handrail
    parts.append(s3d.at(s3d.material(s3d.box("badge_printer", 180, 60, 120), *DARK), x=0, y=-110, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("chrome_rail", 480, 36, 36), *CHROME), x=0, y=-150, z=640))
    asm = s3d.assembly("ev_red_carpet_vip_tablet_kiosk", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
