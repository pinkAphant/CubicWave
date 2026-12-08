"""Space-age rocket-launcher high striker tower with sliding puck and beacon."""
import sand3d as s3d

WIDTH = 1100
DEPTH = 1450
HEIGHT = 4100

RED = ("painted_metal", "#C83228")
ALU = ("aluminium", "#C8D0D8")
BEACON = ("light", "#FFAA22")
DARK = ("painted_metal", "#22262C")


def build():
    parts = []
    # Base plinth seated at z=0
    plinth = s3d.at(s3d.material(s3d.box("tower_plinth", WIDTH, DEPTH, 220), *DARK), z=0)
    parts.append(plinth)

    # Tail-fin tower (z=220..3900)
    fin_l = s3d.at(s3d.material(s3d.box("tail_fin_left", 120, 900, 3680), *RED), x=-320, z=220)
    fin_r = s3d.at(s3d.material(s3d.box("tail_fin_right", 120, 900, 3680), *RED), x=320, z=220)
    fin_back = s3d.at(s3d.material(s3d.box("tail_fin_back", 760, 120, 3680), *RED), y=380, z=220)
    parts.extend([fin_l, fin_r, fin_back])

    # Sliding rocket puck on central rail (z=1400..1720)
    rail = s3d.at(s3d.material(s3d.box("center_guide_rail", 160, 160, 3400), *ALU), z=220)
    puck = s3d.at(s3d.material(s3d.box("rocket_puck", 420, 420, 320), *ALU), z=1400)
    parts.extend([rail, puck])

    # Flashing nosecone beacon at top (z=3900..4100)
    with s3d.facets(12):
        beacon = s3d.at(s3d.material(s3d.cone("nosecone_beacon", 480, 200, d2=40), *BEACON), z=3900)
        parts.append(beacon)

    return s3d.assembly("ev_high_striker_rocket_launcher_tower", *parts)
