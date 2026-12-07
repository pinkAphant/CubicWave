"""litter_coffee_cup_scattered — 280x240x148 mm trio of disposable street coffee cups.

Two standing large cups, one tipped tall cup wedged diagonally between them; faceted
white foam cup cones with tan birch cardboard heat sleeves and stepped black/white
plastic sip lids, every cup touching its neighbour at z=0. Dynamic physics prop (0.3 kg).
Materials: foam, birch, plastic.
"""
import sand3d as s3d

FOAM = ("foam", "#f2efe6")
SLEEVE = ("birch", "#b08a52")
LID_DK = ("plastic", "#2c2c2e")
LID_WT = ("plastic", "#e8e6e0")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "cup_a_body",
    "mass_kg": {"cup_a_body": 0.3},
    "root_extras": {"propRole": "litter_coffee_cup", "socketType": "prop", "contactDots": []},
}


def _standing(tag, x, y, lid_mat):
    parts = []
    body = s3d.cone(f"{tag}_body", 66, 128, d2=92)
    parts.append(s3d.material(s3d.at(body, x=x, y=y, z=0), *FOAM))
    sleeve = s3d.cone(f"{tag}_sleeve", 82, 52, d2=96)
    parts.append(s3d.material(s3d.at(sleeve, x=x, y=y, z=42), *SLEEVE))
    lid = s3d.cylinder(f"{tag}_lid", 96, 20)
    parts.append(s3d.material(s3d.at(lid, x=x, y=y, z=128), *lid_mat))
    return parts


def build():
    parts = []
    with s3d.facets(6):
        parts += _standing("cup_a", -92, -78, LID_DK)
        parts += _standing("cup_b", 92, 78, LID_WT)
        # tipped tall cup wedged diagonally between both standing cups
        body = s3d.cone("cup_c_body", 62, 180, d2=92)
        parts.append(s3d.material(s3d.at(body, x=-63, y=-53, z=48, rx=90, rz=130), *FOAM))
        sleeve = s3d.cone("cup_c_sleeve", 74, 52, d2=88)
        parts.append(s3d.material(s3d.at(sleeve, x=-29, y=-24, z=48, rx=90, rz=130), *SLEEVE))
        lid = s3d.cylinder("cup_c_lid", 96, 10)
        parts.append(s3d.material(s3d.at(lid, x=74, y=63, z=48, rx=90, rz=130), *LID_DK))
    return s3d.assembly("litter_coffee_cup_scattered", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/litter_coffee_cup_scattered.glb")
