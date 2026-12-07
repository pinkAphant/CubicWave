"""C12 3000x3000x3000 mm basement structural girder bay seated at z=0: central 110 mm diameter `painted_metal` (#5a312c) steel lally column (`s3d.facets(12)`) resting on a 240x240x24 mm `steel` (#42464b) bolted baseplate, topped by a 3000 mm long, 220 mm wide, 240 mm tall flanged `steel` (#55302a) I-beam spanning X at z=2760..3000 mm with welded bearing cap plate."""
import sand3d as s3d

CHALK = ("painted_metal", "#d8d4c8")
STEEL = ("steel", "#42464b")
BRASS = ("brass", "#d4af37")
DARK = ("painted_metal", "#5a312c")

PIECE_META = {
    "mass_kg": {"body": 240.0},
    "no_collider": [],
}


def build():
    # 240 x 240 x 24 mm bolted baseplate, 4 x 36 mm countersunk bolts (d=36, h=22, z=2..24)
    baseplate = s3d.material(
        s3d.at(s3d.box("body", 240, 240, 24), z=0),
        *STEEL,
    )
    bolts = [
        s3d.material(
            s3d.at(s3d.extrude("bolt", s3d.polygon(12, 36), 22), x=bx, y=by, z=2),
            *BRASS,
        )
        for bx in (-84, 84)
        for by in (-84, 84)
    ]
    baseplate = s3d.join(baseplate, *bolts)

    # 110 mm diameter steel lally column (s3d.facets(12) gives 12 flat faces)
    lally = s3d.material(
        s3d.at(s3d.extrude("lally_column", s3d.polygon(12, 110), 2736), z=24),
        *DARK,
    )

    # 3000 mm long, 220 mm wide, 240 mm tall flanged I-beam spanning X at z=2760..3000 mm
    # (flanges 200 mm wide, 24 mm thick, 240 mm tall, 2400 mm chord length)
    beam = s3d.material(
        s3d.at(s3d.box("body", 2400, 200, 24), z=2760),
        *CHALK,
    )
    beam = s3d.join(
        beam,
        s3d.material(
            s3d.at(s3d.box("flange_top", 2400, 200, 24), z=2960),
            *CHALK,
        ),
        s3d.material(
            s3d.at(s3d.box("flange_foot", 2400, 200, 24), z=2760),
            *CHALK,
        ),
        s3d.material(
            s3d.at(s3d.box("flange_l", 24, 200, 240), x=-1188, z=2760),
            *CHALK,
        ),
        s3d.material(
            s3d.at(s3d.box("flange_r", 24, 200, 240), x=1188, z=2760),
            *CHALK,
        ),
    )

    # welded bearing cap plate (2400 x 2400 x 36 mm cap board, 4 x 300 mm bolt holes)
    cap_plate = s3d.material(
        s3d.at(s3d.box("cap_plate", 2400, 2400, 36), z=2960),
        *BRASS,
    )
    bolts = [
        s3d.material(
            s3d.at(s3d.box("cap_bolt", 300, 300, 28), x=bx, y=by, z=2964),
            *BRASS,
        )
        for bx in (-840, 840)
        for by in (-840, 840)
    ]
    cap_plate = s3d.join(cap_plate, *bolts)

    return s3d.assembly("c12_rambler_bsmt_lally_beam_3x3", baseplate, lally, beam, cap_plate)
