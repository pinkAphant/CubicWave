"""Rust C12 hazmat skin vending machine seated at z=0: yellow and charcoal hazard-striped armored vending machine with glass display front, keypad, and chute."""
import sand3d as s3d

YELLOW = ("painted_metal", "#E5B822")
CHARCOAL = ("painted_metal", "#2A2D34")
GLASS = ("glass", "#DFF2F6")
STEEL = ("brushed_steel", "#A7B0B8")
GLOW = ("light", "#FFB830")


def build():
    parts = []
    # Armored cabinet with recessed front display bay
    cab = s3d.box("vending_cabinet", 800, 800, 1900)
    cab = s3d.cut(cab, s3d.at(s3d.box("display_bay", 640, 120, 900), y=-360, z=700))
    parts.append(s3d.material(cab, *YELLOW))
    # Charcoal hazard stripe bands across the front
    for i, z in enumerate((120, 1680)):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"hazard_band_{i}", 800, 20, 120), y=-405, z=z), *CHARCOAL))
    # Recessed glass display window with glowing product shelves
    parts.append(s3d.material(
        s3d.at(s3d.box("display_glass", 620, 16, 860), y=-352, z=720), *GLASS))
    for i, z in enumerate((800, 1100, 1400)):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"product_shelf_{i}", 600, 60, 20), y=-300, z=z), *GLOW))
    # Keypad and coin mech on the right front
    parts.append(s3d.material(
        s3d.at(s3d.box("keypad", 120, 40, 200), x=270, y=-420, z=1000), *CHARCOAL))
    parts.append(s3d.material(
        s3d.at(s3d.box("coin_mech", 140, 40, 260), x=270, y=-420, z=1300), *STEEL))
    # Dispensing chute at the bottom front
    parts.append(s3d.material(
        s3d.at(s3d.box("dispense_chute", 500, 60, 260), x=-60, y=-420, z=200), *CHARCOAL))
    return s3d.assembly("c12_hazard_vending_machine", *parts)
