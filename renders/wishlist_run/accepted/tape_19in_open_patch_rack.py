"""Open 19-inch 42U telecom patch rack with six populated server blades."""
import sand3d as s3d

STEEL = ("steel", "#383C42")
BLADE = ("painted_metal", "#282B30")
LED = ("light", "#44DD66")

WIDTH = 600
DEPTH = 520
HEIGHT = 1980


def build():
    parts = []
    # Bolted base feet at z=0
    for side, fx in [("left", -260), ("right", 260)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"base_foot_{side}", 80, DEPTH, 40), *STEEL), x=fx, z=0))

    # Twin slotted upright rails (z=40..1980)
    for side, rx in [("left", -260), ("right", 260)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"upright_rail_{side}", 80, 80, HEIGHT - 40), *STEEL), x=rx, y=-220, z=40))
        parts.append(s3d.at(s3d.material(s3d.box(f"rear_rail_{side}", 80, 80, HEIGHT - 40), *STEEL), x=rx, y=220, z=40))
        parts.append(s3d.at(s3d.material(s3d.box(f"top_rail_{side}", 80, 360, 40), *STEEL), x=rx, z=HEIGHT - 40))

    # Six populated server blades, fan trays, and link LEDs
    for i in range(6):
        bz = 220 + i * 260
        parts.append(s3d.at(s3d.material(s3d.box(f"server_blade_{i}", 440, 420, 120), *BLADE), z=bz))
        parts.append(s3d.at(s3d.material(s3d.box(f"fan_tray_{i}", 440, 24, 120), *STEEL), y=-216, z=bz))
        parts.append(s3d.at(s3d.material(s3d.box(f"link_led_{i}", 24, 16, 24), *LED), x=180, y=-224, z=bz + 48))

    return s3d.assembly("tape_19in_open_patch_rack", *parts)
