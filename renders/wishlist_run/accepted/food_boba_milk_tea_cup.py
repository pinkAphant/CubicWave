"""Clear plastic bubble-tea cup with tapioca pearls, brown sugar swirls, and wide straw."""
import sand3d as s3d

GLASS = ("glass", "#e6f4fa")
MILK_TEA = ("water", "#d9b890")
BOBA = ("glossy_plastic", "#231814")
STRAW = ("plastic", "#ff5983")
LID = ("plastic", "#f4f6f8")


def build():
    parts = []
    with s3d.facets(8):
        # Clear tapered plastic cup (h=140, d=92)
        cup_outer = s3d.at(s3d.cone("boba_cup_outer", 76, 140, 92), z=0)
        cup_cut = s3d.at(s3d.cone("boba_cup_cut", 66, 132, 82), z=8)
        parts.append(s3d.material(s3d.cut(cup_outer, cup_cut), *GLASS))

        # Milk tea fill (h=118, d=82)
        parts.append(s3d.material(s3d.at(s3d.cylinder("milk_tea_fill", 82, 118), z=8), *MILK_TEA))

        # Dark boba pearls at base (z=8..32)
        for i, (px, py) in enumerate([(-18, -12), (0, -18), (18, -10), (-12, 14), (12, 16), (0, 0)]):
            parts.append(s3d.material(s3d.at(s3d.sphere(f"boba_pearl_{i}", 18), x=px, y=py, z=8), *BOBA))

        # Translucent dome lid (z=140..156)
        parts.append(s3d.material(s3d.at(s3d.cylinder("boba_lid", 94, 16), z=140), *LID))

    with s3d.facets(6):
        # Wide pink straw (d=16, h=185)
        parts.append(s3d.material(s3d.at(s3d.cylinder("boba_straw", 16, 185), x=14, y=8, z=0), *STRAW))

    return s3d.assembly("food_boba_milk_tea_cup", *parts)
