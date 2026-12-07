"""C12 3000x6000x1500 mm concrete street-plaza Euro-gap module seated at z=0: 200 mm base slab, mellow 2400 mm launch bank rising z=200..900 with recessed steel toe plate, abrupt 600 mm vertical step-up gap face, and 2600 mm upper landing deck at z=1500 with brushed-steel angle-iron coping on the drop edge."""
import sand3d as s3d

W, D = 3000, 6000
BASE_H = 200
BANK_TOP = 900
DECK_TOP = 1500
CONC = ("concrete", "#d6d2c6")
STEEL = ("brushed_steel", "#aeb5bc")


def build():
    slab = s3d.material(s3d.box("eurogap_base_slab", W, D, BASE_H), *CONC)
    # launch bank: y -2880..-480 rising 200 -> 900
    bank = s3d.material(s3d.wedge("eurogap_launch_bank", W, 2400, BANK_TOP - BASE_H), *CONC)
    bank = s3d.at(bank, y=-1680, z=BASE_H)
    # recessed steel toe entry plate on the slab at the bank foot
    toe = s3d.material(s3d.box("eurogap_toe_plate", W - 12, 108, 24), *STEEL)
    toe = s3d.at(toe, y=-2940, z=BASE_H)
    # abrupt 600 mm vertical step-up gap face
    gap_face = s3d.material(s3d.box("eurogap_step_face", W, 200, DECK_TOP - BANK_TOP), *CONC)
    gap_face = s3d.at(gap_face, y=-380, z=BANK_TOP)
    # upper landing deck y -280..2320, top z=1500
    deck = s3d.material(s3d.box("eurogap_landing_deck", W, 2600, DECK_TOP - BASE_H), *CONC)
    deck = s3d.at(deck, y=1020, z=BASE_H)
    # angle-iron coping proud on the drop edge of the gap face
    coping = s3d.material(s3d.box("eurogap_coping", W - 12, 60, 60), *STEEL)
    coping = s3d.at(coping, y=-510, z=DECK_TOP - 60)
    return s3d.assembly("c12_skate_eurogap_3x6", slab, bank, toe, gap_face, deck, coping)
