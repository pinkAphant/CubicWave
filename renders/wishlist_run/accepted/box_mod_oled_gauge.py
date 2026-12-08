"""Dashboard-styled box mod with dual circular OLED gauges and chrome top tank."""
import sand3d as s3d

BODY = ("painted_metal", "#38444E")
SCREEN = ("glass", "#101418")
GLOW = ("light", "#FFE066")
CHROME = ("chrome", "#C0C8D0")
GLASS = ("glass", "#D8EEF4")


def build():
    parts = []
    # Main box mod chassis (42 x 26 x 96 at z=0)
    parts.append(s3d.at(s3d.material(s3d.box("mod_chassis", 42, 26, 96), *BODY), z=0))
    # Front OLED screen + dual circular speedometer gauges
    parts.append(s3d.at(s3d.material(s3d.box("oled_screen", 32, 4, 48), *SCREEN), y=-13, z=34))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("gauge_left", 18, 4), *GLOW), x=-8, y=-14, z=58, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("gauge_right", 18, 4), *GLOW), x=8, y=-14, z=58, rx=90))
    # Chrome top tank + glass reservoir + mouthpiece
    parts.append(s3d.at(s3d.material(s3d.box("chrome_tank", 34, 22, 24), *CHROME), z=96))
    parts.append(s3d.at(s3d.material(s3d.box("tank_glass", 26, 14, 12), *GLASS), z=104))
    parts.append(s3d.at(s3d.material(s3d.box("drip_tip", 14, 12, 8), *SCREEN), z=128))
    return s3d.assembly("box_mod_oled_gauge", *parts)
