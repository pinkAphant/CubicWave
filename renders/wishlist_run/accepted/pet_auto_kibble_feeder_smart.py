"""Smart Wi-Fi automatic pet kibble dispenser with translucent hopper."""
import sand3d as s3d

PLASTIC = ("plastic", "#F4F4F0")
GLASS = ("glass", "#DCE8EE")
KIBBLE = ("oak", "#8C5A32")
CHROME = ("chrome", "#DCE2E8")
LED = ("light", "#38B6FF")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("feeder_base", 220, 24), *PLASTIC), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("feeder_body", 204, 196), *PLASTIC), z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hopper_glass", 184, 140), *GLASS), z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("kibble_fill", 164, 96), *KIBBLE), z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hopper_lid", 210, 24), *PLASTIC), z=336))
        parts.append(s3d.at(s3d.material(s3d.box("led_status", 48, 12, 16), *LED), y=-102, z=140))
    parts.append(s3d.at(s3d.material(s3d.box("chrome_tray", 120, 72, 16), *CHROME), y=-118, z=24))
    return s3d.assembly("pet_auto_kibble_feeder_smart", *parts)
