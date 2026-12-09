"""Hanami cherry-blossom picnic tarp and feast spread (1800x1400x240mm)."""
import sand3d as s3d

BLUE_TARP = ("plastic", "#2568C4")
LACQUER = ("glossy_plastic", "#2A2C30")
RED_LID = ("glossy_plastic", "#B82E2E")
STEEL = ("brushed_steel", "#C4C9CF")
CUP = ("plastic", "#F4F2EC")


def build():
    parts = []
    # Folded blue groundsheet tarp
    parts.append(s3d.at(s3d.material(s3d.box("tarp_base", 1800, 1400, 24), *BLUE_TARP), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("tarp_fold_1", 1760, 1360, 20), *BLUE_TARP), z=24))
    # Tiered lacquer bento box
    parts.append(s3d.at(s3d.material(s3d.box("bento_lower", 320, 240, 64), *LACQUER), x=-260, y=-120, z=44))
    parts.append(s3d.at(s3d.material(s3d.box("bento_upper", 300, 220, 56), *RED_LID), x=-260, y=-120, z=108))
    # Insulated steel thermos
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("thermos_body", 140, 220), *STEEL), x=280, y=80, z=44))
        parts.append(s3d.at(s3d.material(s3d.cylinder("thermos_cap", 146, 44), *LACQUER), x=280, y=80, z=264))
        # Paper tea cups
        for cx, cy in ((-120, 220), (40, 260), (200, -180)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tea_cup_{cx}_{cy}", 76, 90), *CUP), x=cx, y=cy, z=44))
    return s3d.assembly("wf_jp_hanami_picnic_mat", *parts)
