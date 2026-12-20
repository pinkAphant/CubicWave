"""Folding 4-panel DJ booth facade with backlit frosted acrylic front panels."""
import sand3d as s3d

METAL = ("painted_metal", "#1A1D22")
STEEL = ("steel", "#2D323A")
LED = ("light", "#40D8FF")
ACRYLIC = ("plastic", "#DCEEF2")
RUBBER = ("rubber", "#141619")

WIDTH = 1850
DEPTH = 780
HEIGHT = 1180


def build():
    parts = []
    # Dual deck shelf at z=740..780 (top at 780)
    shelf = s3d.at(s3d.material(s3d.box("dj_shelf_deck", WIDTH, DEPTH, 40), *STEEL), z=740)
    parts.append(shelf)

    # 4 folding vertical panels (z=0..740) with backlit frosted acrylic front panels
    panel_w = 440
    gap = 20
    total_w = 4 * panel_w + 3 * gap
    x0 = -total_w // 2 + panel_w // 2
    for i in range(4):
        px = x0 + i * (panel_w + gap)
        frame = s3d.at(s3d.material(s3d.box(f"booth_panel_{i}", panel_w, 28, 740), *METAL), x=px, y=-370, z=0)
        acrylic = s3d.at(s3d.material(s3d.box(f"acrylic_panel_{i}", panel_w - 40, 12, 520), *ACRYLIC), x=px, y=-382, z=110)
        led_strip = s3d.at(s3d.material(s3d.box(f"led_strip_{i}", panel_w - 40, 10, 20), *LED), x=px, y=-382, z=650)
        parts.extend([frame, acrylic, led_strip])

    # Side end panels connecting shelf to floor
    for side, sx in [("left", -WIDTH // 2 + 14), ("right", WIDTH // 2 - 14)]:
        end_panel = s3d.at(s3d.material(s3d.box(f"end_panel_{side}", 28, DEPTH - 40, 740), *METAL), x=sx, z=0)
        parts.append(end_panel)

    return s3d.assembly("ev_dj_booth_led_front_facade", *parts)
