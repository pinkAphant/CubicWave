"""smash_box_cardboard_medium: smashable taped corrugated cardboard moving box at z=0 (480x380x380mm).

Crisp chamfered kraft-tan cardboard carton (480x368x368) with a proud center packing-tape seam strip (60x12mm) running across the top and down both ends, plus a crisp white shipping label block on the +Y face.
"""
import sand3d as s3d

KRAFT = ("birch", "#C7A06A")
TAPE = ("plastic", "#D8D2C4")
LABEL = ("ceramic", "#F2F2EC")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "smash_box_cardboard_medium",
    "mass_kg": {"smash_box_cardboard_medium": 3.0},
    "root_extras": {"propRole": "smashable_box", "socketType": "prop", "contactDots": []},
}


def build():
    carton = s3d.material(s3d.chamfer(s3d.box("carton_body", 480, 368, 368), 6), *KRAFT)
    s3d.at(carton, z=0)

    tape_top = s3d.material(s3d.box("tape_seam_top", 60, 368, 12), *TAPE)
    s3d.at(tape_top, z=368)
    tape_front = s3d.material(s3d.box("tape_seam_front", 60, 12, 368), *TAPE)
    s3d.at(tape_front, y=-184, z=0)
    tape_back = s3d.material(s3d.box("tape_seam_back", 60, 12, 368), *TAPE)
    s3d.at(tape_back, y=184, z=0)

    label = s3d.material(s3d.box("ship_label", 160, 10, 110), *LABEL)
    s3d.at(label, x=140, y=185, z=120)

    return s3d.assembly(
        "smash_box_cardboard_medium", carton, tape_top, tape_front, tape_back, label)
