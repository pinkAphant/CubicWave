"""Shenmue sakuragaoka_moss covered front porch stair entry with mailbox."""
import sand3d as s3d

PINE = ("pine", "#7C5836")
MOSS_STONE = ("rock", "#5C6B57")
ROOF_TILE = ("ceramic", "#3E4A52")
MAILBOX = ("painted_metal", "#4A6B58")


def build():
    parts = []
    # Stone foundation plinth (950 x 1400 x 120)
    plinth = s3d.at(s3d.material(s3d.box("porch_stone_plinth", 950, 1400, 120), *MOSS_STONE), x=0, y=0, z=0)
    parts.append(plinth)

    # Two timber steps (z = 120..240..360)
    step_1 = s3d.at(s3d.material(s3d.box("porch_step_1", 760, 260, 120), *PINE), x=0, y=-570, z=120)
    step_2 = s3d.at(s3d.material(s3d.box("porch_step_2", 760, 260, 120), *PINE), x=0, y=-310, z=240)
    deck = s3d.at(s3d.material(s3d.box("porch_timber_deck", 910, 840, 120), *PINE), x=0, y=240, z=240)
    parts.extend([step_1, step_2, deck])

    # Four timber posts + pitched roof canopy (top at z = 1400)
    for px in (-400, 400):
        for py in (-140, 540):
            post = s3d.at(s3d.material(s3d.box(f"porch_post_{px}_{py}", 76, 76, 920), *PINE), x=px, y=py, z=360)
            parts.append(post)

    roof = s3d.at(s3d.material(s3d.box("porch_roof_canopy", 950, 1100, 120), *ROOF_TILE), x=0, y=0, z=1280)
    parts.append(roof)

    # Handrail on left side
    rail_post = s3d.at(s3d.material(s3d.box("porch_handrail_post", 56, 56, 720), *PINE), x=-400, y=-440, z=360)
    rail = s3d.at(s3d.material(s3d.box("porch_handrail", 56, 420, 48), *PINE), x=-400, y=-230, z=1032)
    parts.extend([rail_post, rail])

    # Real mailbox on post at front-right
    mb_post = s3d.at(s3d.material(s3d.box("mailbox_post", 64, 64, 760), *PINE), x=340, y=-620, z=120)
    mb_box = s3d.at(s3d.material(s3d.box("mailbox_body", 160, 280, 140), *MAILBOX), x=340, y=-620, z=880)
    parts.extend([mb_post, mb_box])

    return s3d.assembly("shenmue_sakura_porch_stair_entry", *parts)
