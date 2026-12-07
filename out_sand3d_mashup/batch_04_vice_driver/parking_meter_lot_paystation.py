"""Multi-space parking lot paystation kiosk with solar panel (480x380x1680mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#264653")
ACCENT = ("painted_metal", "#2A9D8F")
METAL = ("aluminium", "#E9C46A")
GLASS = ("glass", "#DFF2F8")
STEEL = ("steel", "#262A30")
LIGHT = ("light", "#FF3B30")


def build():
    parts = []
    # Multi-space parking lot paystation cabinet with keypad and solar top
    parts.append(s3d.material(s3d.box("plinth_1", 460, 380, 120), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet_2", 420, 320, 1340), *BODY), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("face_plate_3", 340, 28, 620), *METAL), y=-166, z=760))
    parts.append(s3d.at(s3d.material(s3d.box("display_4", 220, 20, 140), *GLASS), y=-178, z=1180))
    parts.append(s3d.at(s3d.material(s3d.box("keypad_5", 180, 22, 160), *STEEL), y=-178, z=960))
    parts.append(s3d.at(s3d.material(s3d.box("coin_slot_6", 100, 24, 120), *ACCENT), x=100, y=-178, z=800))
    parts.append(s3d.at(s3d.material(s3d.box("solar_mount_7", 480, 360, 50), *STEEL), z=1480, rx=18))
    parts.append(s3d.at(s3d.material(s3d.box("solar_panel_8", 440, 320, 24), *ACCENT), z=1530, rx=18))
    return s3d.assembly("parking_meter_lot_paystation", *parts)
