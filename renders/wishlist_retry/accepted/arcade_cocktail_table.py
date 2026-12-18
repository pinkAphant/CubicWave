"""Sit-down walnut cocktail arcade table seated at z=0."""
import sand3d as s3d

WALNUT = ("walnut", "#68442A")
GLASS = ("glass", "#D4EEF4")
LIGHT = ("light", "#48E8FF")
STEEL = ("steel", "#282C32")
CHROME = ("chrome", "#D2D8DE")
RED = ("plastic", "#E83838")


def build():
    parts = []
    # Four steel legs at z=0..620
    for i, (lx, ly) in enumerate(((-320, -220), (320, -220), (-320, 220), (320, 220))):
        parts.append(s3d.at(s3d.material(s3d.box(f"cocktail_leg_{i}", 56, 56, 620), *STEEL), x=lx, y=ly, z=0))

    # Walnut lower chassis & top slab (z=620..740)
    parts.append(s3d.at(s3d.material(s3d.box("cocktail_chassis", 740, 520, 60), *WALNUT), z=620))
    parts.append(s3d.at(s3d.material(s3d.box("cocktail_top_slab", 840, 620, 60), *WALNUT), z=680))

    # Recessed glass top over glowing CRT screen (z=740..780)
    parts.append(s3d.at(s3d.material(s3d.box("crt_screen_glow", 520, 340, 24), *LIGHT), z=740))
    parts.append(s3d.at(s3d.material(s3d.box("glass_top_cover", 560, 380, 16), *GLASS), z=764))

    # Opposing joysticks & buttons on side control decks (z=740..780)
    with s3d.facets(6):
        for side, sx in (("left", -340), ("right", 340)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"stick_shaft_{side}", 14, 48), *CHROME), x=sx, y=0, z=740))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"stick_ball_{side}", 34), *RED), x=sx, y=0, z=778))
            for b_i, by in enumerate((-44, 44)):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"btn_{side}_{b_i}", 22, 12), *RED), x=sx, y=by, z=740))

    return s3d.assembly("arcade_cocktail_table", *parts)
