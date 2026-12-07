"""c12_skate_rollin_bank_3x3: 28-degree concrete roll-in bank with steel toe plate."""
import sand3d as s3d

CONCRETE = ("concrete", "#d6d2c6")
STEEL = ("steel", "#8c939b")


def build():
    slab = s3d.material(
        s3d.at(s3d.box("base_slab", 3000, 3000, 200), z=0), *CONCRETE)
    deck = s3d.material(
        s3d.at(s3d.box("upper_entry_deck", 3000, 600, 1300), y=1200, z=200), *CONCRETE)
    bank = s3d.material(
        s3d.at(s3d.box("rollin_bank", 2984, 2728, 200), y=-205, z=654, rx=28.4), *CONCRETE)
    plate = s3d.material(
        s3d.at(s3d.box("toe_transition_plate", 2960, 300, 14), y=-1340, z=190), *STEEL)
    shoulder_l = s3d.material(
        s3d.at(s3d.box("shoulder_left", 300, 1900, 120), x=-1330, y=-200, z=541, rx=28.4), *CONCRETE)
    shoulder_r = s3d.material(
        s3d.at(s3d.box("shoulder_right", 300, 1900, 120), x=1330, y=-200, z=541, rx=28.4), *CONCRETE)
    return s3d.assembly(
        "c12_skate_rollin_bank_3x3", slab, deck, bank, plate, shoulder_l, shoulder_r)
