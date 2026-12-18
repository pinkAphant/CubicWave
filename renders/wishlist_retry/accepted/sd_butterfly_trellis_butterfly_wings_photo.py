"""Giant spring butterfly-wings photo backdrop seated at z=0 (1650x380x1750 mm).

Weighted painted_metal (#EAE6EC) stand supporting symmetrical faceted painted_metal
(#98D8F4) and painted_metal (#F4A8C8) cutout wings with leaf (#4E8234) flower trim.
"""
import sand3d as s3d

STAND = ("painted_metal", "#EAE6EC")
BLUE = ("painted_metal", "#98D8F4")
PINK = ("painted_metal", "#F4A8C8")
LEAF = ("leaf", "#4E8234")

PIECE_META = {
    "dynamic_root": False,
    "root_node": "stand_foot",
    "mass_kg": {"stand_foot": 40.0},
}


def build():
    parts = []
    # Weighted stand: foot plate, twin posts, head arch
    parts.append(s3d.material(s3d.box("stand_foot", 1650, 380, 60), *STAND))
    parts.append(s3d.at(s3d.material(s3d.box("stand_post_l", 90, 90, 1000), *STAND), x=-620, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("stand_post_r", 90, 90, 1000), *STAND), x=620, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("stand_head_arch", 1330, 90, 90), *STAND), z=1060))

    # Symmetrical faceted cutout wings (octagons), blue outer / pink inner
    for side, sx in (("l", -1), ("r", 1)):
        parts.append(s3d.at(s3d.material(s3d.extrude(f"wing_outer_{side}", s3d.polygon(8, 760), 40), *BLUE),
                            x=sx * 420, y=20, z=950, rx=90))
        parts.append(s3d.at(s3d.material(s3d.extrude(f"wing_inner_{side}", s3d.polygon(8, 520), 40), *PINK),
                            x=sx * 260, y=-20, z=760, rx=90))
        # leaf flower trim at wing roots
        parts.append(s3d.at(s3d.material(s3d.box(f"flower_trim_{side}", 120, 60, 120), *LEAF),
                            x=sx * 120, y=-40, z=640))

    # Central body bar linking the wings
    parts.append(s3d.at(s3d.material(s3d.box("body_bar", 120, 60, 560), *STAND), z=620))
    return s3d.assembly("sd_butterfly_trellis_butterfly_wings_photo", *parts)
