"""Two-piece molded plastic airline pet travel kennel with wire gate."""
import sand3d as s3d

PLASTIC_TOP = ("plastic", "#D8DEE6")
PLASTIC_TUB = ("plastic", "#2E5B68")
CHROME = ("chrome", "#C8D0D8")


def build():
    parts = []
    # Lower tub (640 x 440 x 220)
    tub_outer = s3d.at(s3d.material(s3d.box("lower_tub", 640, 440, 220), *PLASTIC_TUB), z=0)
    tub_cav = s3d.at(s3d.box("tub_cavity", 600, 400, 200), z=20)
    parts.append(s3d.cut(tub_outer, tub_cav))

    # Upper shell (640 x 440 x 240)
    top_outer = s3d.at(s3d.material(s3d.box("upper_shell", 640, 440, 240), *PLASTIC_TOP), z=220)
    top_cav = s3d.at(s3d.box("top_cavity", 600, 400, 220), z=200)
    parts.append(s3d.cut(top_outer, top_cav))

    # Chrome wire grill door on front (-Y)
    for gx in (-220, -110, 0, 110, 220):
        parts.append(s3d.at(s3d.material(s3d.box(f"grille_v_{gx}", 14, 14, 380), *CHROME), x=gx, y=-214, z=40))
    for gz in (60, 180, 300, 400):
        parts.append(s3d.at(s3d.material(s3d.box(f"grille_h_{gz}", 560, 14, 14), *CHROME), y=-214, z=gz))

    # Top carry handle
    parts.append(s3d.at(s3d.material(s3d.box("handle_bar", 220, 36, 24), *PLASTIC_TUB), z=436))
    parts.append(s3d.at(s3d.material(s3d.box("handle_l", 24, 36, 30), *PLASTIC_TUB), x=-98, z=410))
    parts.append(s3d.at(s3d.material(s3d.box("handle_r", 24, 36, 30), *PLASTIC_TUB), x=98, z=410))

    return s3d.assembly("pet_carrier_crate_airline", *parts)
