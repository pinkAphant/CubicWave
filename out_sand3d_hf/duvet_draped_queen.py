"""Hollow queen duvet with puffy saddle top, corner drapes and white cuff."""
import sand3d as s3d

W, D, H = 1720, 1700, 360
FABRIC = ("fabric", "#5D7060")
LINING = ("fabric", "#F2EFE9")


def _loft_solid(name, sections, mat=FABRIC):
    return s3d.material(s3d.loft(name, *sections), *mat)


def build():
    deck = _loft_solid("puffy_quilted_saddle_top", [
        s3d.at(s3d.rect(W, 1500), y=-100, z=265),
        s3d.at(s3d.rect(W, 1500), y=-100, z=310),
        s3d.at(s3d.rect(W - 20, 1480), y=-100, z=360),
    ])
    skirts = []
    for sx, tag in ((-1, "l"), (1, "r")):
        skirts.append(_loft_solid(f"sculpted_side_corner_fold_{tag}", [
            s3d.at(s3d.rect(40, 1420), x=sx * 840, y=-140, z=0),
            s3d.at(s3d.rect(40, 1470), x=sx * 826, y=-115, z=130),
            s3d.at(s3d.rect(40, 1500), x=sx * 840, y=-100, z=265),
        ]))
    foot = _loft_solid("sculpted_foot_corner_folds", [
        s3d.at(s3d.rect(1560, 40), y=-830, z=0),
        s3d.at(s3d.rect(1600, 40), y=-816, z=130),
        s3d.at(s3d.rect(1640, 40), y=-830, z=265),
    ])
    cuff_lining = s3d.at(s3d.material(s3d.box("crisp_white_percale_lining", W, 200, 35), *LINING),
                         y=750, z=275)
    cuff_roll = s3d.at(s3d.material(s3d.box("folded_queen_collar_cuff", W, 200, 50), *FABRIC),
                       y=750, z=310)
    return s3d.assembly("duvet_draped_queen", deck, *skirts, foot, cuff_lining, cuff_roll)
