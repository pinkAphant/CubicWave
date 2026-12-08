"""Woven wicker picnic hamper open with folded gingham blanket and plates (440x310x260 mm)."""
import sand3d as s3d

WICKER = ("oak", "#b58352")
LEATHER = ("leather", "#6e3820")
RED = ("fabric", "#d42626")
WHITE = ("fabric", "#f6f6f2")
CERAMIC = ("ceramic", "#f6f2e8")


def build():
    parts = []
    # Woven wicker basket body (hollowed)
    parts.append(s3d.at(s3d.material(s3d.box("basket_floor", 420, 290, 24), *WICKER), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("basket_wall_f", 420, 24, 140), *WICKER), y=-133, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("basket_wall_b", 420, 24, 140), *WICKER), y=133, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("basket_wall_l", 24, 242, 140), *WICKER), x=-198, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("basket_wall_r", 24, 242, 140), *WICKER), x=198, z=24))
    # Leather straps
    parts.append(s3d.at(s3d.material(s3d.box("strap_l", 24, 296, 150), *LEATHER), x=-120, z=10))
    parts.append(s3d.at(s3d.material(s3d.box("strap_r", 24, 296, 150), *LEATHER), x=120, z=10))
    # Folded gingham blanket draped over front edge
    parts.append(s3d.at(s3d.material(s3d.box("blanket_fold", 340, 180, 36), *RED), y=-110, z=140))
    parts.append(s3d.at(s3d.material(s3d.box("blanket_stripe", 340, 40, 10), *WHITE), y=-110, z=176))
    # Two ceramic plates resting on top
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("plate_1", 150, 16), *CERAMIC), x=-90, y=20, z=164))
        parts.append(s3d.at(s3d.material(s3d.cylinder("plate_2", 150, 16), *CERAMIC), x=90, y=20, z=164))
    # Arched leather handle
    parts.append(s3d.at(s3d.material(s3d.box("handle_bar", 240, 24, 24), *LEATHER), z=236))
    parts.append(s3d.at(s3d.material(s3d.box("handle_post_l", 24, 24, 80), *LEATHER), x=-120, z=160))
    parts.append(s3d.at(s3d.material(s3d.box("handle_post_r", 24, 24, 80), *LEATHER), x=120, z=160))
    return s3d.assembly("hobby_picnic_basket_wicker_set", *parts)
