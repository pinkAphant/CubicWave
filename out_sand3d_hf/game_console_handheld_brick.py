"""Chunky retro upright pocket handheld game console standing on its flat bottom edge."""
import sand3d as s3d

BODY_W = 92
BODY_D = 30
BODY_H = 150

BEIGE = ("plastic", "#CFCBC0")
BEZEL_DARK = ("plastic", "#4A4E54")
SCREEN_SAGE = ("glass", "#7E9864")
BATTERY_RED = ("light", "#E53935")
RUBBER_BLK = ("rubber", "#23262A")
MAGENTA_BTN = ("glossy_plastic", "#B8326A")


def build():
    parts = []
    # Main upright body with bottom-right rounded corner chamfer (92 x 32 x 150)
    hw = BODY_W // 2
    pts = [(-hw, 0), (hw - 16, 0), (hw, 16), (hw, BODY_H), (-hw, BODY_H)]
    body = s3d.material(s3d.extrude("console_body", s3d.poly(pts), BODY_D), *BEIGE)
    parts.append(s3d.at(body, y=0, z=0, rx=90))

    # Recessed sage-green dot-matrix screen bezel & glass screen on front face (y = -30)
    parts.append(s3d.at(s3d.material(s3d.box("screen_bezel", 72, 10, 58), *BEZEL_DARK), y=-30, z=82))
    parts.append(s3d.at(s3d.material(s3d.box("screen_glass", 52, 10, 44), *SCREEN_SAGE), y=-31, z=89))
    parts.append(s3d.at(s3d.material(s3d.box("battery_led", 10, 10, 10), *BATTERY_RED), x=-29, y=-31, z=110))

    # Black rubber cross D-pad (non-overlapping 3-piece cross)
    parts.append(s3d.at(s3d.material(s3d.box("dpad_vert", 10, 10, 28), *RUBBER_BLK), x=-22, y=-30, z=32))
    parts.append(s3d.at(s3d.material(s3d.box("dpad_left", 10, 10, 10), *RUBBER_BLK), x=-32, y=-30, z=41))
    parts.append(s3d.at(s3d.material(s3d.box("dpad_right", 10, 10, 10), *RUBBER_BLK), x=-12, y=-30, z=41))

    # Twin angled magenta A/B buttons
    with s3d.facets(8):
        btn_b = s3d.material(s3d.cylinder("button_b", 14, 10), *MAGENTA_BTN)
        btn_a = s3d.material(s3d.cylinder("button_a", 14, 10), *MAGENTA_BTN)
        parts.append(s3d.at(btn_b, x=14, y=-26, z=38, rx=90))
        parts.append(s3d.at(btn_a, x=30, y=-26, z=50, rx=90))

    return s3d.assembly("game_console_handheld_brick", *parts)
