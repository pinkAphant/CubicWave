"""Split foyer with a recessed double-door coat closet."""
import sand3d as s3d
from c12_rambler_common import box, louvered_leaf

OAK = ("oak", "#b98d59")
BIRCH = ("birch", "#ece7dc")
CHROME = ("chrome", "#c5cbd1")
LIGHT = ("light", "#fff2d4")
PIECE_META = {"colliderMode": "trimesh", "mass_kg": {"coat_closet_l_hinge": 24.0, "coat_closet_r_hinge": 24.0}}


def build():
    parts = [box("oak_floor", 3000, 3000, 200, OAK),
             box("ceiling_soffit", 3000, 3000, 200, BIRCH, z=2800),
             box("closet_light", 400, 400, 30, LIGHT, x=-1050, z=2770, emission=1.0),
             box("closet_back", 100, 2000, 2400, BIRCH, x=-1450, z=200),
             box("closet_upper_shelf", 580, 1800, 60, BIRCH, x=-1190, z=2100)]
    rod = s3d.material(s3d.at(s3d.cylinder("coat_rod", 50, 1600), x=-1150, z=1800, rx=90, anchor="center"), *CHROME)
    parts.append(rod)
    left_jamb = box("coat_left_jamb", 100, 100, 2200, BIRCH, x=-800, y=-850, z=200)
    right_jamb = box("coat_right_jamb", 100, 100, 2200, BIRCH, x=-800, y=850, z=200)
    parts.extend((left_jamb, right_jamb, box("coat_header", 100, 1800, 500, BIRCH, x=-800, z=2400)))
    left = s3d.at(louvered_leaf("coat_door_l", 740, 2070, BIRCH, x=-380, z=10), rz=90, x=-800, z=200)
    right = s3d.at(louvered_leaf("coat_door_r", 740, 2070, BIRCH, x=380, z=10), rz=90, x=-800, z=200)
    s3d.joint("coat_closet_l_hinge", left, on=s3d.bbox(left_jamb, "+Y-Z"), axis="Z", range=(-105, 0))
    s3d.joint("coat_closet_r_hinge", right, on=s3d.bbox(right_jamb, "-Y-Z"), axis="Z", range=(0, 105))
    parts.extend((left, right))
    return s3d.assembly("c12_rambler_split_vestibule_coat_3x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_rambler_split_vestibule_coat_3x3.glb")
