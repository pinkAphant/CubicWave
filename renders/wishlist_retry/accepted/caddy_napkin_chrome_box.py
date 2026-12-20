"""Classic 50s chrome spring-loaded tabletop napkin dispenser with napkins."""
import sand3d as s3d

CHROME = ("chrome", "#C8D0D6")
NAPKIN = ("fabric", "#F4F0E6")


def build():
    parts = []
    # Brushed chrome base tray (140 x 110 x 12)
    parts.append(s3d.at(s3d.material(s3d.box("chrome_base", 140, 110, 12), *CHROME), z=0))
    # Rear vertical chrome spine (140 x 16 x 148)
    parts.append(s3d.at(s3d.material(s3d.box("chrome_spine", 140, 16, 148), *CHROME), y=47, z=12))
    # Left & right side chrome walls (12 x 94 x 120)
    parts.append(s3d.at(s3d.material(s3d.box("chrome_wall_l", 12, 94, 120), *CHROME), x=-64, y=-8, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("chrome_wall_r", 12, 94, 120), *CHROME), x=64, y=-8, z=12))
    # Front angled chrome cover plate (116 x 12 x 116)
    parts.append(s3d.at(s3d.material(s3d.box("chrome_front_cover", 116, 12, 116), *CHROME), y=-49, z=12))
    # Folded paper napkins peeking out the top
    parts.append(s3d.at(s3d.material(s3d.box("napkin_stack", 114, 76, 28), *NAPKIN), y=2, z=132))
    asm = s3d.assembly("caddy_napkin_chrome_box", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
