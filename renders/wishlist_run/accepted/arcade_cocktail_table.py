"""Sit-down walnut cocktail arcade table with glass CRT and opposing joysticks."""
import sand3d as s3d

WALNUT = ("walnut", "#68442A")
GLASS = ("glass", "#D4EEF4")
LIGHT = ("light", "#48E8FF")
STEEL = ("steel", "#23262C")
CHROME = ("chrome", "#D0D6DC")
RED = ("glossy_plastic", "#E83838")


def build():
    parts = []
    # Four tapered walnut legs at z=0..620
    with s3d.facets(8):
        for lx in (-360, 360):
            for ly in (-250, 250):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"cocktail_leg_{lx}_{ly}", 48, 620), *WALNUT), x=lx, y=ly, z=0))

    # Lower walnut apron frame at z=580..620
    apron_f = s3d.at(s3d.material(s3d.box("apron_front", 760, 36, 40), *WALNUT), y=-250, z=580)
    apron_b = s3d.at(s3d.material(s3d.box("apron_back", 760, 36, 40), *WALNUT), y=250, z=580)
    apron_l = s3d.at(s3d.material(s3d.box("apron_left", 36, 500, 40), *WALNUT), x=-360, z=580)
    apron_r = s3d.at(s3d.material(s3d.box("apron_right", 36, 500, 40), *WALNUT), x=360, z=580)
    parts.extend([apron_f, apron_b, apron_l, apron_r])

    # Walnut tabletop deck at z=620..660
    deck = s3d.at(s3d.material(s3d.box("cocktail_deck", 840, 620, 40), *WALNUT), z=620)
    parts.append(deck)

    # Recessed CRT screen + glowing cyan display at z=660..720
    crt_bezel = s3d.at(s3d.material(s3d.box("crt_bezel", 560, 420, 60), *STEEL), z=660)
    crt_glow = s3d.at(s3d.material(s3d.box("crt_screen_glow", 480, 340, 12), *LIGHT), z=716)
    parts.extend([crt_bezel, crt_glow])

    # Protective glass top pane at z=720..740
    glass_top = s3d.at(s3d.material(s3d.box("glass_top_pane", 820, 600, 20), *GLASS), z=720)
    parts.append(glass_top)

    # Opposing chrome joystick shafts + red balltops seated on deck at z=660..740
    with s3d.facets(6):
        for side, jy in (("front", -260), ("back", 260)):
            shaft = s3d.at(s3d.material(s3d.cylinder(f"joystick_shaft_{side}", 14, 56), *CHROME), y=jy, z=660)
            ball = s3d.at(s3d.material(s3d.sphere(f"joystick_ball_{side}", 36), *RED), y=jy, z=704)
            parts.extend([shaft, ball])

    return s3d.assembly("arcade_cocktail_table", *parts)
