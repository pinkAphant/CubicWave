"""bench_horizontal_band_saw — 540x1180x1080 mm metal-cutting horizontal band saw."""
import sand3d as s3d

GREEN = ("painted_metal", "#386E42")
BLACK = ("painted_metal", "#23262A")
STEEL = ("brushed_steel", "#AEB6BE")
CHROME = ("chrome", "#D9DEE3")


def build():
    parts = []
    # welded stand: two side plates + lower shelf + upper bed
    for sx in (-230, 230):
        parts.append(s3d.at(s3d.material(s3d.box(f"stand_plate_{sx}", 40, 560, 760), *GREEN), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 420, 520, 30), *GREEN), z=200))
    parts.append(s3d.at(s3d.material(s3d.box("saw_bed", 500, 620, 60), *GREEN), z=760))
    # stock vise on the bed
    parts.append(s3d.at(s3d.material(s3d.box("vise_body", 160, 220, 90), *BLACK), x=-120, y=-120, z=820))
    parts.append(s3d.at(s3d.material(s3d.box("vise_jaw", 160, 40, 90), *STEEL), x=-120, y=-250, z=820))
    # hinged overhead blade bow with twin pulleys
    bow = []
    bow.append(s3d.at(s3d.material(s3d.box("bow_arm", 40, 40, 260), *GREEN), x=200, y=200, z=820))
    bow.append(s3d.at(s3d.material(s3d.box("bow_top", 40, 420, 40), *GREEN), x=200, y=0, z=1040))
    bow.append(s3d.at(s3d.material(s3d.box("blade_strip", 12, 380, 12), *CHROME), x=200, y=0, z=830))
    with s3d.facets(10):
        bow.append(s3d.at(s3d.material(s3d.cylinder("pulley_front", 120, 40), *BLACK), x=180, y=-190, z=880, ry=90))
        bow.append(s3d.at(s3d.material(s3d.cylinder("pulley_rear", 120, 40), *BLACK), x=180, y=190, z=880, ry=90))
    bow_group = s3d.group("bow_group", *bow)
    s3d.joint("bow_hinge", bow_group, on=s3d.bbox(parts[1], "+X+Z"), kind="revolute", axis="X", range=(0, 45))
    parts.append(bow_group)
    return s3d.assembly("bench_horizontal_band_saw", *parts)
