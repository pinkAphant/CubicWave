"""Outdoor fiesta mariachi bandstand with stairs, railing, and papel-picado canopy."""
import sand3d as s3d

OAK = ("oak", "#6B4226")
IRON = ("steel", "#23262C")
PINK = ("fabric", "#E0287A")
TEAL = ("fabric", "#18A89B")
YELLOW = ("fabric", "#F2C428")


def build():
    parts = []
    # Raised oak deck (2800 x 1400 x 400 at y=+200)
    deck = s3d.at(s3d.material(s3d.box("bandstand_deck", 2800, 1400, 400), *OAK), y=200, z=0)
    parts.append(deck)

    # Front stairs (200 mm rise per step, 2800 mm wide)
    step_1 = s3d.at(s3d.material(s3d.box("bandstand_step_1", 2800, 300, 200), *OAK), y=-650, z=0)
    step_2 = s3d.at(s3d.material(s3d.box("bandstand_step_2", 2800, 300, 400), *OAK), y=-350, z=0)
    parts.extend([step_1, step_2])

    # Wrought-iron railing along back and sides (z=400..1200)
    for rx in (-1360, 1360):
        rail_side = s3d.at(s3d.material(s3d.box(f"rail_side_{rx}", 40, 1400, 40), *IRON), x=rx, y=200, z=1160)
        parts.append(rail_side)
        for py in (-450, 200, 850):
            post = s3d.at(s3d.material(s3d.box(f"rail_post_{rx}_{py}", 40, 40, 760), *IRON), x=rx, y=py, z=400)
            parts.append(post)

    back_rail = s3d.at(s3d.material(s3d.box("rail_back", 2760, 40, 40), *IRON), y=860, z=1160)
    parts.append(back_rail)
    for bx in (-900, -450, 0, 450, 900):
        bpost = s3d.at(s3d.material(s3d.box(f"rail_bpost_{bx}", 40, 40, 760), *IRON), x=bx, y=860, z=400)
        parts.append(bpost)

    # 4 corner canopy columns (z=400..2200)
    for cx in (-1320, 1320):
        for cy in (-420, 820):
            col = s3d.at(s3d.material(s3d.box(f"canopy_col_{cx}_{cy}", 80, 80, 1800), *OAK), x=cx, y=cy, z=400)
            parts.append(col)

    # Pitched papel-picado canopy roof (z=2200..2600)
    roof = s3d.at(s3d.material(s3d.wedge("canopy_roof", 2800, 1800, 400), *PINK), y=200, z=2200)
    parts.append(roof)

    # Colorful papel-picado bunting valance along front eave
    for i, bx in enumerate(range(-1200, 1201, 400)):
        mat = [PINK, TEAL, YELLOW][i % 3]
        flag = s3d.at(s3d.material(s3d.box(f"bunting_{i}", 240, 20, 160), *mat), x=bx, y=-680, z=2040)
        parts.append(flag)

    return s3d.assembly("wf_ddlm_fiesta_acoustic_stage", *parts)
