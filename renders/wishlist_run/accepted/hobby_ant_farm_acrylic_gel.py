"""Illuminated blue-gel acrylic ant farm habitat with carved tunnels."""
import sand3d as s3d

BASE_DARK = ("plastic", "#23262C")
GEL_BLUE = ("glass", "#2A8CE8")
LED_GLOW = ("light", "#42B8FF")


def build():
    parts = []
    # Dark plastic base tray (180 x 65 x 24 mm at z=0..24)
    base = s3d.at(s3d.material(s3d.box("ant_farm_base", 180, 65, 24), *BASE_DARK), z=0)
    parts.append(base)

    # Translucent blue gel block (168 x 53 x 96 mm at z=24..120)
    gel = s3d.at(s3d.material(s3d.box("blue_gel_block", 168, 53, 96), *GEL_BLUE), z=24)
    parts.append(gel)

    # Glowing LED underglow strip (172 x 57 x 8 mm at z=20..28, bridging base and gel)
    led = s3d.at(s3d.material(s3d.box("led_underglow_strip", 172, 57, 8), *LED_GLOW), z=20)
    parts.append(led)

    # Dark plastic top lid (180 x 65 x 25 mm at z=120..145)
    lid = s3d.at(s3d.material(s3d.box("ant_farm_lid", 180, 65, 25), *BASE_DARK), z=120)
    parts.append(lid)

    return s3d.assembly("hobby_ant_farm_acrylic_gel", *parts)
