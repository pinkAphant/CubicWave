"""Halloween phantom organ prop with skull finials and glowing green pipes."""
import sand3d as s3d

BLACK_METAL = ("painted_metal", "#202228")
BONE = ("ceramic", "#E4DDD0")
CHROME = ("chrome", "#BCC6D0")
GREEN_LIGHT = ("light", "#6BFF5E")

WIDTH = 1220
DEPTH = 520
HEIGHT = 1650


def build():
    parts = []
    # Black-lacquered console (1220 x 520 x 860)
    console = s3d.at(s3d.material(s3d.box("organ_console", WIDTH, DEPTH, 860), *BLACK_METAL), z=0)
    parts.append(console)

    # 9 chrome pipes with eerie green uplights (z = 860..1650)
    with s3d.facets(8):
        for i in range(9):
            px = -480 + i * 120
            ph = 620 + (i % 3) * 60
            pipe = s3d.at(s3d.material(s3d.cylinder(f"chrome_pipe_{i}", 64, ph), *CHROME), x=px, y=80, z=860)
            uplight = s3d.at(s3d.material(s3d.cylinder(f"green_uplight_{i}", 56, 24), *GREEN_LIGHT), x=px, y=80, z=860)
            parts.extend([pipe, uplight])

    # Music desk with 2 ceramic skull finials reaching z=1650
    desk = s3d.at(s3d.material(s3d.box("music_desk", 640, 180, 40), *BLACK_METAL), y=-180, z=880)
    parts.append(desk)
    with s3d.facets(6):
        for sx in (-240, 240):
            skull = s3d.at(s3d.material(s3d.sphere(f"skull_finial_{sx}", 120), *BONE), x=sx, y=-180, z=1530)
            parts.append(skull)

    return s3d.assembly("sd_haunted_pipe_organ_skull_keyboard_prop", *parts)
