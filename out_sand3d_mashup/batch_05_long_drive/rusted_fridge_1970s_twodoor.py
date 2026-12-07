"""Tall yellowed 1970s two-door top-freezer refrigerator with rusted lower corner (780x710x1720 mm)."""
import sand3d as s3d

AVOCADO = ("painted_metal", "#9C9870")
RUST = ("steel", "#704228")
CHROME = ("chrome", "#BFC6CC")
BLACK = ("plastic", "#24262A")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("toe_grille", 760, 680, 95), *BLACK))
    parts.append(s3d.at(s3d.material(s3d.box("cabinet", 780, 640, 1625), *AVOCADO), y=25, z=95))
    # Main lower door + upper freezer door
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("main_door", 772, 68, 1110), *AVOCADO), 10), y=-315, z=105))
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("freezer_door", 772, 68, 475), *AVOCADO), 10), y=-315, z=1230))
    # Vertical chrome handles
    parts.append(s3d.at(s3d.material(s3d.box("h_main", 26, 44, 240), *CHROME), x=-325, y=-360, z=920))
    parts.append(s3d.at(s3d.material(s3d.box("h_frz", 26, 44, 180), *CHROME), x=-325, y=-360, z=1290))
    # Rusted corner patch
    parts.append(s3d.at(s3d.material(s3d.box("rust_patch", 240, 12, 220), *RUST), x=240, y=-350, z=115))
    asm = s3d.assembly("rusted_fridge_1970s_twodoor", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
