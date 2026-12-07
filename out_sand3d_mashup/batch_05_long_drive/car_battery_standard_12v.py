"""Standard 12V lead-acid car battery with 6 filler caps, lead posts, and carry strap (260x175x225 mm)."""
import sand3d as s3d

CASE = ("plastic", "#232528")
LID = ("plastic", "#32353A")
LEAD = ("steel", "#8C9298")
RED = ("plastic", "#B82A24")
CAP_YEL = ("plastic", "#D4A52A")


def build():
    parts = []
    parts.append(s3d.chamfer(s3d.material(s3d.box("case", 260, 175, 185), *CASE), 6))
    parts.append(s3d.at(s3d.material(s3d.box("top_lid", 266, 181, 20), *LID), z=180))
    # 6 cell caps in two triplet strips
    with s3d.facets(10):
        for cx in (-92, -56, -20, 20, 56, 92):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cell_cap_{cx}", 24, 14), *CAP_YEL), x=cx, y=22, z=198))
        # Positive (+) and negative (-) tapered lead posts
        parts.append(s3d.at(s3d.material(s3d.cone("pos_post", 20, 26, d2=16), *LEAD), x=-95, y=-54, z=198))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pos_ring", 28, 6), *RED), x=-95, y=-54, z=199))
        parts.append(s3d.at(s3d.material(s3d.cone("neg_post", 18, 26, d2=14), *LEAD), x=95, y=-54, z=198))
    # Folded plastic carry strap over top
    parts.append(s3d.at(s3d.material(s3d.box("strap_bar", 210, 18, 10), *RED), y=62, z=206))
    asm = s3d.assembly("car_battery_standard_12v", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
