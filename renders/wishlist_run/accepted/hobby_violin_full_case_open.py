"""Open hard-shell violin case revealing violin and horsehair bow (780x260x130 mm)."""
import sand3d as s3d

LEATHER = ("leather", "#1E2024")
VELVET = ("velvet", "#8C1D24")
OAK = ("oak", "#A65E28")
BOW_WOOD = ("oak", "#8C522B")


def build():
    parts = []
    # Lower case tub (z=0..64) + upper lid (z=64..130)
    with s3d.facets(8):
        tub = s3d.at(s3d.material(s3d.cylinder("case_tub", 260, 64), *LEATHER), z=0)
        lid = s3d.at(s3d.material(s3d.cylinder("case_lid", 260, 66), *LEATHER), z=64)
        parts.extend([tub, lid])

    # Plush velvet interior lining
    lining = s3d.at(s3d.material(s3d.box("velvet_lining", 220, 720, 14), *VELVET), z=64)
    parts.append(lining)

    # Violin body (lower & upper bouts), neck, fingerboard, chinrest, bridge
    bout_lo = s3d.at(s3d.material(s3d.box("violin_bout_lo", 180, 180, 26), *OAK), x=-120, y=-180, z=78)
    bout_hi = s3d.at(s3d.material(s3d.box("violin_bout_hi", 140, 150, 26), *OAK), x=-120, y=20, z=78)
    neck = s3d.at(s3d.material(s3d.box("violin_neck", 44, 220, 20), *OAK), x=-120, y=200, z=78)
    fingerboard = s3d.at(s3d.material(s3d.box("violin_fingerboard", 48, 280, 12), *LEATHER), x=-120, y=120, z=98)
    chinrest = s3d.at(s3d.material(s3d.box("violin_chinrest", 70, 60, 16), *LEATHER), x=-160, y=-220, z=104)
    bridge = s3d.at(s3d.material(s3d.box("violin_bridge", 40, 12, 14), *OAK), x=-120, y=-60, z=104)
    parts.extend([bout_lo, bout_hi, neck, fingerboard, chinrest, bridge])

    # Horsehair bow resting alongside
    bow_stick = s3d.at(s3d.material(s3d.box("bow_stick", 14, 680, 14), *BOW_WOOD), x=110, y=0, z=78)
    bow_frog = s3d.at(s3d.material(s3d.box("bow_frog", 24, 48, 20), *LEATHER), x=110, y=-300, z=78)
    parts.extend([bow_stick, bow_frog])

    return s3d.assembly("hobby_violin_full_case_open", *parts)
