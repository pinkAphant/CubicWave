"""Sony-PVM style broadcast studio CRT cube with recessed Trinitron screen."""
import sand3d as s3d

METAL = ("painted_metal", "#42464C")
DARK = ("plastic", "#22252A")
SCREEN = ("light", "#E8F0F4")
BTN = ("plastic", "#B8BCC2")


def build():
    parts = []
    # Flat-sided steel cube chassis (380 x 440 x 390)
    chassis = s3d.at(s3d.material(s3d.box("pvm_chassis", 380, 440, 390), *METAL), z=0)
    screen_cav = s3d.at(s3d.box("screen_cavity", 310, 24, 260), x=0, y=-214, z=90)
    chassis = s3d.cut(chassis, screen_cav)
    parts.append(chassis)

    # Recessed Trinitron screen
    parts.append(s3d.at(s3d.material(s3d.box("trinitron_screen", 300, 14, 250), *SCREEN), x=0, y=-202, z=95))

    # Bottom row of pushbuttons
    with s3d.facets(6):
        for i in range(4):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pvm_btn_{i}", 16, 12), *BTN), x=-60 + i * 34, y=-214, z=42, rx=90))

    # Side carrying handles
    for side, sx in [("left", -196), ("right", 196)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"handle_{side}", 16, 120, 24), *DARK), x=sx, y=0, z=180))

    return s3d.assembly("crt_broadcast_pvm_cube", *parts)
