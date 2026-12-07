"""Three-tier plush cat tree tower with sisal scratching posts and cozy condo cube (620x560x1380 mm)."""
import sand3d as s3d

PLUSH = ("fabric", "#D9D2C5")
PLUSH_DARK = ("fabric", "#B8B0A2")
SISAL = ("bark", "#C6935A")
POM = ("fabric", "#E07A8E")


def build():
    parts = []
    # Heavy plush base plinth seated at z=0
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("base_plinth", 620, 560, 42), *PLUSH), 12), z=0))

    # Tier 1: Sisal scratching posts supporting enclosed condo cube (z=42..420)
    with s3d.facets(8):
        for px, py in ((-190, -160), (190, -160), (-190, 140), (190, 140)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"sisal_low_{px}_{py}", 84, 378), *SISAL), x=px, y=py, z=42))

    # Enclosed condo hideout box with front circular-arch doorway (z=420..760)
    condo_outer = s3d.at(s3d.chamfer(s3d.material(s3d.box("condo_box", 420, 380, 340), *PLUSH), 14), y=20, z=420)
    condo_in = s3d.at(s3d.box("condo_cavity", 360, 320, 290), y=20, z=445)
    door_cut = s3d.at(s3d.box("condo_doorway", 190, 80, 210), y=-160, z=455)
    parts.append(s3d.cut(condo_outer, condo_in, door_cut))

    # Tier 2: Mid perch shelf (z=760..800) + upper sisal posts (z=800..1240)
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("mid_perch", 540, 440, 38), *PLUSH_DARK), 14), y=-20, z=760))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("sisal_mid_l", 84, 476), *SISAL), x=-160, y=-40, z=798))
        parts.append(s3d.at(s3d.material(s3d.cylinder("sisal_mid_r", 84, 476), *SISAL), x=160, y=-40, z=798))
        # Tier 3: Top bolstered lounge bed (z=1274..1380)
        parts.append(s3d.at(s3d.material(s3d.cylinder("top_bed_base", 380, 34), *PLUSH), y=-40, z=1274))
        parts.append(s3d.at(s3d.material(s3d.torus("top_bed_bolster", 340, 72), *PLUSH_DARK), y=-40, z=1308))
        # Hanging plush pom-pom toy under top bed
        parts.append(s3d.at(s3d.material(s3d.cylinder("toy_cord", 10, 144), *SISAL), x=110, y=-150, z=1134))
        parts.append(s3d.at(s3d.material(s3d.sphere("toy_pompom", 58), *POM), x=110, y=-150, z=1080))

    return s3d.assembly("pet_cat_tree_condo_3tier", *parts)
