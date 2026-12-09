"""Dual-battery painted_metal box mod with OLED screen, fire button, and glass tank."""
import sand3d as s3d

METAL = ("painted_metal", "#2e343c")
SCREEN = ("light", "#48e8ff")
CHROME = ("chrome", "#c0c8d0")
GLASS = ("glass", "#d4eef4")
STEEL = ("steel", "#23262a")


def build():
    parts = []
    # Main box mod body (54 x 28 x 96 at z=0)
    parts.append(s3d.at(s3d.material(s3d.box("box_mod_body", 54, 28, 96), *METAL), z=0))
    # Vertical OLED screen on front (-Y)
    parts.append(s3d.at(s3d.material(s3d.box("oled_screen", 34, 10, 48), *SCREEN), y=-12, z=28))
    # Chrome fire button on side (+X)
    parts.append(s3d.at(s3d.material(s3d.box("fire_button", 10, 16, 22), *CHROME), x=25, z=62))
    # Top 510 cap + glass sub-ohm tank + steel cap (z=96..134)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_glass", 24, 28), *GLASS), z=96))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_cap", 26, 10), *STEEL), z=124))
    return s3d.assembly("box_mod_dual_18650", *parts)
