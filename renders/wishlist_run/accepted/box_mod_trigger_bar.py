"""Pistol-grip painted_metal trigger-bar box mod seated at z=0."""
import sand3d as s3d

DARK = ("painted_metal", "#22262C")
RED = ("painted_metal", "#C43228")
CYAN = ("light", "#50E4FF")
GLASS = ("glass", "#D8EEF2")


def build():
    parts = []
    # Pistol-grip box mod chassis (56 x 32 x 136)
    parts.append(s3d.at(s3d.material(s3d.box("mod_chassis", 56, 32, 118), *DARK), z=0))
    # Full-height red squeeze fire bar on front (-Y)
    parts.append(s3d.at(s3d.material(s3d.box("squeeze_fire_bar", 24, 10, 96), *RED), y=-18, z=14))
    # Cyan OLED screen on top
    parts.append(s3d.at(s3d.material(s3d.box("oled_screen", 36, 20, 10), *CYAN), z=118))
    # Clear bubble tank on top
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("bubble_tank", 34, 24), *GLASS), x=8, y=4, z=112))
    asm = s3d.assembly("box_mod_trigger_bar", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
