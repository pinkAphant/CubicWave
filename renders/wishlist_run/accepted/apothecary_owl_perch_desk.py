"""Wizard's Owl-Perch Writing Desk 1140x620x1380 mm seated at z=0: oak writing desk with side T-perch holding a sculpted barn owl and inkpot."""
import sand3d as s3d

OAK = ("oak", "#6B462A")
PERCH = ("oak", "#7A5230")
OWL = ("plastic", "#DFD8C8")
OWL_DARK = ("plastic", "#8A7B66")
INK = ("glass", "#22283A")


def build():
    parts = []
    # Writing desk: 1140 x 620 x 760
    parts.append(s3d.at(s3d.material(s3d.box("desk_top", 1140, 620, 40), *OAK), z=720))
    for sx in (-520, 520):
        for sy in (-260, 260):
            parts.append(s3d.at(s3d.material(s3d.box(f"desk_leg_{sx}_{sy}", 50, 50, 720), *OAK), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("desk_apron", 1040, 30, 120), *OAK), y=260, z=600))
    # Side T-perch post on the right end
    parts.append(s3d.at(s3d.material(s3d.box("perch_base", 120, 120, 30), *PERCH), x=450, y=0, z=760))
    parts.append(s3d.at(s3d.material(s3d.box("perch_post", 60, 60, 420), *PERCH), x=450, y=0, z=790))
    parts.append(s3d.at(s3d.material(s3d.box("perch_crossbar", 240, 70, 40), *PERCH), x=450, y=0, z=1210))
    # Sculpted barn owl perched on the crossbar
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("owl_body", 150), *OWL), x=450, y=0, z=1250))
        parts.append(s3d.at(s3d.material(s3d.sphere("owl_head", 110), *OWL), x=450, y=-20, z=1330))
        parts.append(s3d.at(s3d.material(s3d.cone("owl_beak", 26, 40, d2=6), *OWL_DARK), x=450, y=-70, z=1370, rx=90))
        parts.append(s3d.at(s3d.material(s3d.sphere("owl_eyes", 60), *OWL_DARK), x=450, y=-60, z=1380))
    # Inkpot with quill on the desk
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("inkpot", 90, 110), *INK), x=-380, y=120, z=760))
    parts.append(s3d.at(s3d.material(s3d.box("quill", 16, 16, 260), *OWL), x=-380, y=120, z=860, ry=15))
    return s3d.assembly("apothecary_owl_perch_desk", *parts)
