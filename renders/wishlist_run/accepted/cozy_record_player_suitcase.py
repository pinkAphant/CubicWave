"""Open retro teal suitcase portable vinyl record player with spinning record and chrome tonearm."""
import sand3d as s3d

LEATHER = ("leather", "#42A8A8")
FABRIC = ("fabric", "#F4EFE4")
VINYL = ("glossy_plastic", "#181A1E")
CHROME = ("chrome", "#D8DEE6")
BRASS = ("brass", "#D8A84E")

W, D, H = 360, 280, 135


def build():
    parts = []
    # Lower leather suitcase tub (z=0..68) hollowed inside
    tub_outer = s3d.at(s3d.material(s3d.box("suitcase_tub", W, D, 68), *LEATHER), z=0)
    tub_cav = s3d.at(s3d.box("suitcase_tub_cav", W - 24, D - 24, 56), z=12)
    parts.append(s3d.cut(tub_outer, tub_cav))

    # Cream fabric inner deck seated on tub floor
    parts.append(s3d.at(s3d.material(s3d.box("inner_fabric_deck", W - 28, D - 28, 14), *FABRIC), z=12))

    # Folded-open leather lid standing upright at rear (z=68..135)
    lid = s3d.at(s3d.material(s3d.box("suitcase_open_lid", W, 24, H - 68), *LEATHER), y=D // 2 - 12, z=68)
    parts.append(lid)

    # Brass latches on front
    for lx in (-110, 110):
        parts.append(s3d.at(s3d.material(s3d.box(f"brass_latch_{lx}", 28, 12, 24), *BRASS), x=lx, y=-D // 2 - 4, z=44))

    # Spinning 7-inch vinyl record on platter
    with s3d.facets(12):
        platter = s3d.at(s3d.material(s3d.cylinder("turntable_platter", 140, 10), *CHROME), x=-40, y=-10, z=26)
        record = s3d.at(s3d.material(s3d.cylinder("vinyl_record", 176, 10), *VINYL), x=-40, y=-10, z=36)
        label = s3d.at(s3d.material(s3d.cylinder("record_label", 56, 12), *BRASS), x=-40, y=-10, z=36)
        parts.extend([platter, record, label])

    # Chrome tonearm base + arm reaching over record
    parts.append(s3d.at(s3d.material(s3d.box("tonearm_base", 36, 36, 24), *CHROME), x=120, y=60, z=26))
    parts.append(s3d.at(s3d.material(s3d.box("tonearm_wand", 14, 130, 10), *CHROME), x=120, y=10, z=44))

    return s3d.assembly("cozy_record_player_suitcase", *parts)
