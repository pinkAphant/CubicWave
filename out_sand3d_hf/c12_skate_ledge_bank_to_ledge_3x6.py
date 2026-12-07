"""C12 3000x6000x1380 mm street-plaza bank-to-ledge module seated at z=0: 200 mm concrete slab rising via a 24-degree smooth bank (2200 mm run to z=1100) into a 750 mm wide, 280 mm raised flat grind ledge (top z=1380) running 2800 mm along the upper deck with brushed-steel coping caps on both top edges."""
import sand3d as s3d

W, D = 3000, 6000
BASE_H = 200
DECK_TOP = 1100
LEDGE_TOP = 1380
CONC = ("concrete", "#d6d2c6")
IRON = ("brushed_steel", "#b5bcc4")


def build():
    slab = s3d.material(s3d.box("bankledge_base_slab", W, D, BASE_H), *CONC)
    bank = s3d.material(s3d.wedge("bankledge_bank", W, 2200, DECK_TOP - BASE_H), *CONC)
    bank = s3d.at(bank, y=-1900, z=BASE_H)
    deck = s3d.material(s3d.box("bankledge_upper_deck", W, 3800, DECK_TOP - BASE_H), *CONC)
    deck = s3d.at(deck, y=1100, z=BASE_H)
    # grind ledge body, topped by two brushed-steel coping caps
    ledge = s3d.material(s3d.box("bankledge_grind_ledge", 750, 2800, LEDGE_TOP - DECK_TOP - 40), *CONC)
    ledge = s3d.at(ledge, x=-600, y=1600, z=DECK_TOP)
    cop_l = s3d.material(s3d.box("bankledge_coping_l", 60, 2788, 40), *IRON)
    cop_l = s3d.at(cop_l, x=-960, y=1600, z=LEDGE_TOP - 40)
    cop_r = s3d.material(s3d.box("bankledge_coping_r", 60, 2788, 40), *IRON)
    cop_r = s3d.at(cop_r, x=-240, y=1600, z=LEDGE_TOP - 40)
    return s3d.assembly("c12_skate_ledge_bank_to_ledge_3x6", slab, bank, deck, ledge, cop_l, cop_r)
