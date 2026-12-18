"""Electric violet and chrome cyber apothecary mixing table."""
import sand3d as s3d

VIOLET = ("painted_metal", "#7B2CBF")
CHROME = ("chrome", "#CFD4DA")
GLASS = ("glass", "#DFF2F6")
REAGENT = ("light", "#39FF14")
DARK = ("painted_metal", "#23262D")

WIDTH = 1300
DEPTH = 700
HEIGHT = 1050


def build():
    parts = []
    # Four chrome legs at z=0..860
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-590, -290), (590, -290), (-590, 290), (590, 290))):
            leg = s3d.at(s3d.material(s3d.cylinder(f"chrome_leg_{i}", 48, 860), *CHROME), x=lx, y=ly, z=0)
            parts.append(leg)

    # Lower violet shelf at z=220..260
    lower_shelf = s3d.at(s3d.material(s3d.box("lower_reagent_shelf", 1220, 620, 40), *VIOLET), z=220)
    parts.append(lower_shelf)

    # Main violet tabletop at z=860..920
    top = s3d.at(s3d.material(s3d.box("violet_tabletop", WIDTH, DEPTH, 60), *VIOLET), z=860)
    parts.append(top)

    # Back reagent shelf uprights & shelf at z=920..1300
    for i, ux in enumerate((-610, 610)):
        upright = s3d.at(s3d.material(s3d.box(f"back_upright_{i}", 40, 40, 380), *CHROME), x=ux, y=290, z=920)
        parts.append(upright)
    back_shelf = s3d.at(s3d.material(s3d.box("back_reagent_shelf", 1260, 140, 36), *VIOLET), y=290, z=1120)
    parts.append(back_shelf)

    # Glowing reagent vials on back shelf
    with s3d.facets(8):
        for i, vx in enumerate((-420, -280, -140, 0, 140, 280, 420)):
            vial = s3d.at(s3d.material(s3d.cylinder(f"reagent_glow_{i}", 44, 140), *REAGENT), x=vx, y=290, z=1156)
            parts.append(vial)

    # Mortar bowl on tabletop (hollowed with cut)
    mortar_outer = s3d.at(s3d.cylinder("mortar_outer", 180, 140), x=-340, y=-40, z=920)
    mortar_cut = s3d.at(s3d.cylinder("mortar_cut", 120, 120), x=-340, y=-40, z=960)
    mortar = s3d.material(s3d.cut(mortar_outer, mortar_cut), *CHROME)
    parts.append(mortar)

    # Two glass flasks on tabletop
    with s3d.facets(8):
        for i, fx in enumerate((240, 420)):
            flask = s3d.at(s3d.material(s3d.cylinder(f"glass_flask_{i}", 110, 220), *GLASS), x=fx, y=-20, z=920)
            parts.append(flask)

    return s3d.assembly("c12_cyber_mixing_table", *parts)
