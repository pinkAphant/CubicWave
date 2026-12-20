"""210x260x220 mm miniature 5-inch cockpit MFD CRT unit seated at z=0."""
import sand3d as s3d

BOX = ("painted_metal", "#26282C")
BTN = ("plastic", "#3A3E45")
SCREEN = ("light", "#44DD66")


def build():
    parts = []
    # Matte-black avionics box (210 x 260 x 220)
    parts.append(s3d.at(s3d.material(s3d.box("avionics_box", 210, 260, 220), *BOX), z=0))
    # Glowing square phosphor screen on front (-Y)
    parts.append(s3d.at(s3d.material(s3d.box("phosphor_screen", 120, 14, 120), *SCREEN), y=-128, z=50))
    # 16 bezel buttons around screen (top, bottom, left, right)
    with s3d.facets(6):
        for i in range(4):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"btn_top_{i}", 14, 12), *BTN), x=-45 + i * 30, y=-128, z=188, rx=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"btn_bot_{i}", 14, 12), *BTN), x=-45 + i * 30, y=-128, z=18, rx=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"btn_l_{i}", 14, 12), *BTN), x=-82, y=-128, z=50 + i * 30, rx=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"btn_r_{i}", 14, 12), *BTN), x=82, y=-128, z=50 + i * 30, rx=90))
    asm = s3d.assembly("crt_mini_cockpit_mfd", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
