"""Heavy steel-bar industrial compressed-gas cylinder storage cage with 4 gas cylinders."""
import sand3d as s3d

YELLOW = ("painted_metal", "#E4B01E")
GREEN_O2 = ("painted_metal", "#2A7A46")
MAROON_ACET = ("painted_metal", "#7A262E")
BLUE_ARGON = ("painted_metal", "#2C588C")
BRASS = ("brass", "#D6A84C")


def build():
    base = s3d.at(s3d.material(s3d.box("cage_base", 1160, 880, 36), *YELLOW), z=0)
    parts = [base]

    for name, px, py in [
        ("post_fl", -560, -420),
        ("post_fr", 560, -420),
        ("post_bl", -560, 420),
        ("post_br", 560, 420),
    ]:
        parts.append(s3d.at(s3d.material(s3d.box(name, 40, 40, 1724), *YELLOW), x=px, y=py, z=36))

    roof = s3d.at(s3d.material(s3d.box("cage_roof_sheet", 1160, 880, 36), *YELLOW), z=1760)
    roof_crest = s3d.at(s3d.material(s3d.wedge("cage_roof_slope", 1160, 880, 44), *YELLOW), z=1796)
    parts.extend([roof, roof_crest])

    for bx in (-370, -185, 0, 185, 370):
        parts.append(s3d.at(s3d.material(s3d.box(f"back_bar_{bx}", 16, 16, 1724), *YELLOW), x=bx, y=424, z=36))
    for side, sx in [("l", -564), ("r", 564)]:
        for by in (-210, 0, 210):
            parts.append(s3d.at(s3d.material(s3d.box(f"side_bar_{side}_{by}", 16, 16, 1724), *YELLOW), x=sx, y=by, z=36))

    cyl_specs = [
        ("o2_1", GREEN_O2, -360, -140),
        ("o2_2", GREEN_O2, -120, 140),
        ("acet", MAROON_ACET, 120, -140),
        ("argon", BLUE_ARGON, 360, 140),
    ]
    with s3d.facets(12):
        for name, mat, cx, cy in cyl_specs:
            body = s3d.at(s3d.material(s3d.cylinder(f"cyl_{name}", 230, 1240), *mat), x=cx, y=cy, z=36)
            dome = s3d.at(s3d.material(s3d.dome(f"cyl_dome_{name}", 230, 100), *mat), x=cx, y=cy, z=1276)
            valve = s3d.at(s3d.material(s3d.cylinder(f"cyl_valve_{name}", 36, 48), *BRASS), x=cx, y=cy, z=1376)
            parts.extend([body, dome, valve])

    d_frame_l = s3d.at(s3d.material(s3d.box("door_stile_l", 24, 24, 1700), *YELLOW), x=-520, y=-420, z=48)
    d_frame_r = s3d.at(s3d.material(s3d.box("door_stile_r", 24, 24, 1700), *YELLOW), x=520, y=-420, z=48)
    d_rail_t = s3d.at(s3d.material(s3d.box("door_rail_top", 1016, 24, 28), *YELLOW), y=-420, z=1720)
    d_rail_b = s3d.at(s3d.material(s3d.box("door_rail_bot", 1016, 24, 28), *YELLOW), y=-420, z=48)
    d_bar_1 = s3d.at(s3d.material(s3d.box("door_bar_1", 16, 16, 1644), *YELLOW), x=-260, y=-420, z=76)
    d_bar_2 = s3d.at(s3d.material(s3d.box("door_bar_2", 16, 16, 1644), *YELLOW), x=0, y=-420, z=76)
    d_bar_3 = s3d.at(s3d.material(s3d.box("door_bar_3", 16, 16, 1644), *YELLOW), x=260, y=-420, z=76)
    hasp = s3d.at(s3d.material(s3d.box("padlock_hasp", 36, 24, 72), *BRASS), x=504, y=-428, z=900)
    door_group = s3d.group("cage_door_group", d_frame_l, d_frame_r, d_rail_t, d_rail_b, d_bar_1, d_bar_2, d_bar_3, hasp)

    s3d.joint("cylinder_cage_door", door_group, on=s3d.bbox(parts[1], "-Y-Z"), kind="revolute", axis="-Z", range=(0, 115))
    return s3d.assembly("ind_gas_cylinder_cage", *parts, door_group)
