"""King low architectural platform bed with velvet headboard 2060x2180x960mm, headboard +Y."""
import sand3d as s3d

DARK_OAK = ("oak", "#6B4B2E")
OAK = ("oak", "#9C7044")
VELVET = ("velvet", "#4A5560")
FABRIC = ("fabric", "#EEEAE2")


def build():
    plinth = s3d.material(s3d.box("base_plinth", 1860, 1980, 140), *DARK_OAK)
    plinth = s3d.chamfer(plinth, 16)
    deck = s3d.at(s3d.material(s3d.box(
        "overhang_deck", 2060, 2180, 120), *OAK), z=140)
    deck = s3d.chamfer(deck, 24)
    head = s3d.at(s3d.material(s3d.box(
        "velvet_headboard", 2060, 90, 700), *VELVET),
        y=1045, z=260)
    head = s3d.chamfer(head, 18)
    matt = s3d.at(s3d.material(s3d.box(
        "king_mattress", 1930, 2030, 270), *FABRIC), z=260)
    matt = s3d.chamfer(matt, 24)
    return s3d.assembly("bed_king_low_platform", plinth, deck, head, matt)
