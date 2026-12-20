"""Dashboard-styled box mod with dual speedometer OLED gauges and top tank."""
import sand3d as s3d

BODY = ("painted_metal", "#38444E")
GAUGE = ("light", "#FFE066")
CHROME = ("chrome", "#C0C8D0")
GLASS = ("glass", "#D8EEF2")


def build():
    parts = []
    # Main box mod body (52 x 26 x 104 at z=0)
    parts.append(s3d.at(s3d.material(s3d.box("mod_body", 52, 26, 104), *BODY), z=0))
    # Dual circular speedometer-style OLED gauges on front (-Y)
    with s3d.facets(12):
        for i, gz in enumerate((32, 72)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"oled_gauge_{i}", 24, 10), *GAUGE), y=-12, z=gz, rx=90))
    # Chrome top tank + glass chimney + mouthpiece seated at z=104
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("top_tank", 26, 20), *CHROME), z=104))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_glass", 22, 12), *GLASS), z=124))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drip_tip", 10, 10), *CHROME), z=136))
    asm = s3d.assembly("box_mod_oled_gauge", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
