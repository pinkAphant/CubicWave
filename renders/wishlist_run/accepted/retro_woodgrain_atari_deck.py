"""1970s woodgrain 6-switch video computer console seated at z=0."""
import sand3d as s3d

PLASTIC = ("plastic", "#222428")
WALNUT = ("walnut", "#6E462A")
CHROME = ("chrome", "#CFD6DC")
RED = ("plastic", "#C82824")


def build():
    parts = []
    # Ribbed angled top deck (340 x 230 x 88)
    deck_base = s3d.at(s3d.material(s3d.box("console_deck_base", 340, 230, 44), *PLASTIC), z=0)
    deck_top = s3d.at(s3d.material(s3d.box("console_deck_top", 332, 222, 24), *PLASTIC), z=44)
    parts.extend([deck_base, deck_top])

    # Walnut front veneer strip
    veneer = s3d.at(s3d.material(s3d.box("walnut_veneer", 320, 16, 28), *WALNUT), y=-111, z=8)
    parts.append(veneer)

    # Six chrome toggle levers
    with s3d.facets(6):
        for i in range(6):
            lx = -120 + i * 48
            parts.append(s3d.at(s3d.material(s3d.box(f"toggle_{i}", 14, 14, 20), *CHROME), x=lx, y=-40, z=68))

    # Single-button joystick
    with s3d.facets(10):
        stick = s3d.at(s3d.material(s3d.cylinder("joystick_stick", 12, 36), *CHROME), x=110, y=40, z=68)
        knob = s3d.at(s3d.material(s3d.sphere("joystick_knob", 28), *RED), x=110, y=40, z=96)
        parts.extend([stick, knob])

    return s3d.assembly("retro_woodgrain_atari_deck", *parts)
