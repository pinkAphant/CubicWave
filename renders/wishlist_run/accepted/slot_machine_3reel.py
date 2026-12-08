"""Classic 3-reel painted_metal and chrome one-armed bandit slot machine."""
import sand3d as s3d

RED = ("painted_metal", "#B83228")
CHROME = ("chrome", "#C4CCD4")
GOLD = ("brass", "#D8A84E")
LIGHT = ("light", "#FFE45E")
DARK = ("plastic", "#22252A")


def build():
    parts = []
    # Base plinth seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("base_plinth", 580, 520, 120), *CHROME), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet_body", 560, 480, 1080), *RED), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("front_panel", 500, 24, 420), *DARK), y=-246, z=620))
    parts.append(s3d.at(s3d.material(s3d.box("coin_tray", 320, 120, 80), *CHROME), y=-280, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("payout_chute", 200, 60, 120), *GOLD), y=-260, z=420))

    # 3 spinning reels visible through front window
    for i, rx in enumerate((-140, 0, 140)):
        parts.append(s3d.at(s3d.material(s3d.box(f"reel_{i}", 110, 40, 220), *GOLD), x=rx, y=-250, z=720))

    # Side pull lever on +X
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("lever_rod", 24, 320), *CHROME), x=290, y=40, z=760))
        parts.append(s3d.at(s3d.material(s3d.sphere("lever_knob", 64), *GOLD), x=290, y=40, z=1080))

    # Glowing marquee crown
    parts.append(s3d.at(s3d.material(s3d.box("marquee_box", 560, 460, 220), *RED), z=1200))
    parts.append(s3d.at(s3d.material(s3d.box("marquee_light", 480, 24, 140), *LIGHT), y=-236, z=1240))
    parts.append(s3d.at(s3d.material(s3d.box("marquee_top", 580, 480, 40), *CHROME), z=1420))

    return s3d.assembly("slot_machine_3reel", *parts)
