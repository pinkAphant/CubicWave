"""Walk-through venue security metal detector archway with side zone LED bars and overhead control header."""
import sand3d as s3d

PLASTIC = ("plastic", "#3A4048")
DARK = ("plastic", "#22262C")
LED_GREEN = ("light", "#2EE868")
LED_RED = ("light", "#FF3B30")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    parts = []
    # Walk-through security archway (1120 x 680 x 2240)
    parts.append(s3d.at(s3d.material(s3d.box("base_pad_l", 220, 680, 40), *DARK), x=-450, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("base_pad_r", 220, 680, 40), *DARK), x=450, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("arch_pillar_l", 180, 220, 2060), *PLASTIC), x=-450, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("arch_pillar_r", 180, 220, 2060), *PLASTIC), x=450, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("arch_header", 1120, 240, 140), *PLASTIC), z=2100))
    parts.append(s3d.at(s3d.material(s3d.box("led_bar_l", 24, 140, 1680), *LED_GREEN), x=-354, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("led_bar_r", 24, 140, 1680), *LED_GREEN), x=354, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("ctrl_panel", 260, 40, 120), *DARK), x=450, y=-130, z=1180))
    parts.append(s3d.at(s3d.material(s3d.box("status_led", 48, 20, 48), *LED_RED), x=450, y=-152, z=1216))
    return s3d.assembly("ev_crowd_barricade_metal_detector_arch", *parts)
