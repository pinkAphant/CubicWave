"""Wizard's Owl-Perch Writing Desk 1140x620x1380 mm seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#6B462A")
PERCH_OAK = ("oak", "#7A5230")
OWL = ("plastic", "#DFD8C8")
INK = ("ceramic", "#22262E")
PAPER = ("fabric", "#E8E0CC")


def build():
    parts = []
    # Four oak legs (60x60x720)
    with s3d.facets(8):
        for lx in (-510, 510):
            for ly in (-250, 250):
                parts.append(s3d.at(s3d.material(s3d.box(f"desk_leg_{lx}_{ly}", 60, 60, 720), *OAK), x=lx, y=ly, z=0))

    # Desk apron & top (1140 x 620 x 40 at z=720..760)
    parts.append(s3d.at(s3d.material(s3d.box("desk_apron", 1020, 520, 80), *OAK), z=680))
    parts.append(s3d.at(s3d.material(s3d.box("desk_top", 1140, 620, 40), *OAK), z=760))

    # Side T-perch post + crossbar reaching z=1380
    parts.append(s3d.at(s3d.material(s3d.box("perch_post", 56, 56, 620), *PERCH_OAK), x=440, y=220, z=800))
    parts.append(s3d.at(s3d.material(s3d.box("perch_crossbar", 260, 64, 36), *PERCH_OAK), x=440, y=220, z=1344))

    # Sculpted barn owl on perch + inkpot + parchment
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("owl_body", 110, 180, d2=64), *OWL), x=440, y=220, z=1000))
        parts.append(s3d.at(s3d.material(s3d.sphere("owl_head", 84), *OWL), x=440, y=220, z=1170))
        parts.append(s3d.at(s3d.material(s3d.cylinder("inkpot", 76, 90), *INK), x=-360, y=80, z=800))
    parts.append(s3d.at(s3d.material(s3d.box("parchment", 340, 240, 12), *PAPER), x=40, y=-40, z=800))

    return s3d.assembly("apothecary_owl_perch_desk", *parts)
