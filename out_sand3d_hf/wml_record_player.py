"""Retro suitcase turntable styled like a halved watermelon with crimson platter, vinyl LP, tonearm, brass corners, and hinged lid."""
import sand3d as s3d

RIND_DARK = ("leather", "#1F5E2E")
FLESH_RED = ("painted_metal", "#E83B4E")
BRASS = ("brass", "#D8A84E")
CHROME = ("chrome", "#C8CFD6")
VINYL = ("glossy_plastic", "#1B1D20")
RUBBER = ("rubber", "#2A2D30")


def build():
    parts = []
    for i, (fx, fy) in enumerate([(-190, -150), (190, -150), (-190, 150), (190, 150)]):
        parts.append(s3d.at(s3d.material(s3d.box(f"case_foot_{i}", 32, 32, 16), *BRASS), x=fx, y=fy, z=0))

    case_outer = s3d.at(s3d.material(s3d.box("suitcase_base_outer", 440, 360, 110), *RIND_DARK), z=16)
    case_cut = s3d.at(s3d.box("suitcase_well_cut", 396, 316, 64), z=62)
    case_base = s3d.cut(case_outer, case_cut)
    parts.append(case_base)

    deck_plate = s3d.at(s3d.material(s3d.box("turntable_deck_plate", 390, 310, 12), *FLESH_RED), z=62)
    parts.append(deck_plate)

    with s3d.facets(12):
        platter = s3d.at(s3d.material(s3d.cylinder("turntable_platter", 240, 14), *CHROME), x=-40, y=0, z=74)
        vinyl = s3d.at(s3d.material(s3d.cylinder("vinyl_lp_record", 230, 10), *VINYL), x=-40, y=0, z=88)
        label = s3d.at(s3d.material(s3d.cylinder("record_melon_label", 80, 10), *FLESH_RED), x=-40, y=0, z=98)
        spindle = s3d.at(s3d.material(s3d.cylinder("center_spindle", 14, 10), *BRASS), x=-40, y=0, z=108)
        tonearm_base = s3d.at(s3d.material(s3d.cylinder("tonearm_pivot_base", 46, 22), *BRASS), x=140, y=95, z=74)
        parts.extend([platter, vinyl, label, spindle, tonearm_base])

    tonearm_tube = s3d.at(s3d.material(s3d.box("tonearm_tube", 14, 170, 14), *CHROME), x=140, y=15, z=92)
    headshell = s3d.at(s3d.material(s3d.box("cartridge_headshell", 26, 36, 16), *RUBBER), x=140, y=-75, z=88)
    parts.extend([tonearm_tube, headshell])

    lid_outer = s3d.at(s3d.material(s3d.box("suitcase_lid_panel", 440, 360, 44), *RIND_DARK), z=126)
    lid_cut = s3d.at(s3d.box("suitcase_lid_cavity", 396, 316, 28), z=126)
    lid_panel = s3d.cut(lid_outer, lid_cut)
    lid_grille = s3d.at(s3d.material(s3d.box("lid_speaker_grille", 320, 220, 14), *BRASS), z=170)
    lid_group = s3d.group("suitcase_lid_group", lid_panel, lid_grille)
    s3d.joint("suitcase_lid_hinge", lid_group, on=s3d.bbox(case_base, "+Y+Z"), kind="revolute", axis="X", range=(0, 100))
    parts.append(lid_group)

    return s3d.assembly("wml_record_player", *parts)
