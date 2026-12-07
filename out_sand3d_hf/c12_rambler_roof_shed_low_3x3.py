"""C12 3000x3000x900 mm low-slope 3:12 contemporary mid-century shed roof module seated at z=0 (rises 750 mm across 3000 mm depth): charcoal `painted_metal` (#373e45) standing-seam roof deck over `walnut` (#6b482e) exposed underside tongue-and-groove ceiling beams and `aluminium` drip fascia."""
import sand3d as s3d

W, D, H = 3000, 3000, 900
SEAM_W, BEAM_H, BEAM_T = 24, 200, 24
BEAM_Z = 120
BEAM_X = (-1500, 1500)
BEAM_Y = (-1260, -1140)
SLAB_H = H - BEAM_H
SLAB_MAT = ("painted_metal", "#373e45")
BEAM_MAT = ("walnut", "#6b482e")
FASCIA_MAT = ("aluminium", "#8c949e")

PIECE_META = {"no_collider": ["ceiling_groove"]}


def build():
    deck = s3d.material(s3d.at(s3d.box("roof_deck", W, D, SLAB_H), z=BEAM_H),
                        *SLAB_MAT)
    beams = None
    for bx in BEAM_X:
        for by in BEAM_Y:
            beam = s3d.material(
                s3d.at(s3d.box("ceiling_beam", SEAM_W, SEAM_W, BEAM_T), x=bx, y=by,
                       z=BEAM_Z), *BEAM_MAT)
            beams = beam if beams is None else s3d.join(beams, beam)
    deck = s3d.join(deck, beams)
    s3d.material(deck, *SLAB_MAT)
    groove = s3d.at(s3d.box("ceiling_groove", 2500, 2500, 4), z=BEAM_H + SLAB_H - 4)
    deck = s3d.cut(deck, groove)
    fascia = s3d.material(
        s3d.at(s3d.box("drip_fascia", W, 120, 120), y=1380, z=BEAM_H + SLAB_H - 120),
        *FASCIA_MAT)
    return s3d.assembly("c12_rambler_roof_shed_low_3x3", deck, fascia)
