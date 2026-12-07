"""Hollow twin duvet with draped skirts and contrasting folded cuff."""
import sand3d as s3d

W, D, H = 1160, 1560, 320
FABRIC = ("fabric", "#4F6E8A")
LINING = ("fabric", "#EAE5DB")


def _loft_solid(name, sections, mat=FABRIC):
    return s3d.material(s3d.loft(name, *sections), *mat)


def build():
    deck = _loft_solid("lofty_quilted_top_deck", [
        s3d.at(s3d.rect(W, 1380), y=-90, z=240),
        s3d.at(s3d.rect(W, 1380), y=-90, z=320),
    ])
    skirts = []
    for sx, tag in ((-1, "l"), (1, "r")):
        low = s3d.at(s3d.rect(35, 1320), x=sx * 562, y=-120, z=0)
        mid = s3d.at(s3d.rect(35, 1360), x=sx * 552, y=-100, z=120)
        high = s3d.at(s3d.rect(35, 1380), x=sx * 562, y=-90, z=240)
        skirts.append(_loft_solid(f"faceted_side_drape_{tag}", [low, mid, high]))
    foot = _loft_solid("gentle_foot_drape", [
        s3d.at(s3d.rect(1090, 35), y=-762, z=0),
        s3d.at(s3d.rect(1130, 35), y=-752, z=120),
        s3d.at(s3d.rect(W, 35), y=-762, z=240),
    ])
    cuff_lining = s3d.at(s3d.material(s3d.box("exposed_percale_cuff_lining", W, 180, 30), *LINING),
                         y=690, z=250)
    cuff_roll = s3d.at(s3d.material(s3d.box("folded_back_fabric_collar", W, 180, 40), *FABRIC),
                       y=690, z=280)
    return s3d.assembly("duvet_draped_twin", deck, *skirts, foot, cuff_lining, cuff_roll)
