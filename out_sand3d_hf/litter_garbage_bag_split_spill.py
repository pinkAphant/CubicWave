"""litter_garbage_bag_split_spill — 960x780x480 mm raccoon-torn split garbage bag spill.

Collapsed slumped glossy black bag husk on -X with its spilled trail of crumpled
cardboard cartons, two green glass bottles, a crushed beverage can, and soiled foam
trays chaining across the alley floor, every piece touching its neighbour at z=0.
Dynamic physics prop (5 kg). Materials: glossy_plastic, birch, glass, aluminium, foam.
"""
import sand3d as s3d

BAG = ("glossy_plastic", "#232326")
BAG2 = ("glossy_plastic", "#2e2e33")
CARDBOARD = ("birch", "#a9854f")
GLASS_G = ("glass", "#2a6b3a")
ALU = ("aluminium", "#c9ced2")
FOAM = ("foam", "#ece8dc")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "bag_husk",
    "mass_kg": {"bag_husk": 5.0},
    "root_extras": {"propRole": "litter_garbage_spill", "socketType": "prop",
                    "contactDots": []},
}


def build():
    parts = []
    with s3d.facets(8):
        # collapsed slumped bag husk on -X
        husk = s3d.sphere("bag_husk", 480)
        parts.append(s3d.material(s3d.at(husk, x=-230, y=0, z=0), *BAG))
        slump = s3d.box("bag_slump", 240, 280, 170)
        parts.append(s3d.material(s3d.at(slump, x=-200, y=160, z=0, rz=18), *BAG2))
        torn_lip = s3d.cone("torn_opening_lip", 220, 90, d2=140)
        parts.append(s3d.material(s3d.at(torn_lip, x=-40, y=-40, z=180, ry=55), *BAG2))
        # carton chain spilling out of the torn bag
        carton2 = s3d.box("carton_0", 220, 180, 150)
        parts.append(s3d.material(s3d.at(carton2, x=30, y=-120, z=0), *CARDBOARD))
        carton0 = s3d.box("carton_1", 220, 180, 150)
        parts.append(s3d.material(s3d.at(carton0, x=250, y=-150, z=0), *CARDBOARD))
        flap = s3d.box("carton_flap", 200, 90, 14)
        parts.append(s3d.material(s3d.at(flap, x=250, y=-255, z=130, rx=35), *CARDBOARD))
        tray0 = s3d.box("foam_tray_0", 200, 150, 22)
        parts.append(s3d.material(s3d.at(tray0, x=250, y=-315, z=0), *FOAM))
        # green glass bottle bridging carton_0 and carton_2 (axis along -Y)
        bbody = s3d.cylinder("bottle_0_body", 70, 140)
        parts.append(s3d.material(s3d.at(bbody, x=175, y=90, z=35, rx=90), *GLASS_G))
        bneck = s3d.cone("bottle_0_neck", 70, 60, d2=28)
        parts.append(s3d.material(s3d.at(bneck, x=175, y=-50, z=35, rx=90), *GLASS_G))
        carton1 = s3d.box("carton_2", 220, 180, 150)
        parts.append(s3d.material(s3d.at(carton1, x=304, y=160, z=0), *CARDBOARD))
        tray1 = s3d.box("foam_tray_1", 180, 140, 22)
        parts.append(s3d.material(s3d.at(tray1, x=300, y=320, z=0), *FOAM))
        # second green bottle against the far tray (axis along -Y)
        bbody1 = s3d.cylinder("bottle_1_body", 70, 140)
        parts.append(s3d.material(s3d.at(bbody1, x=196, y=386, z=35, rx=90), *GLASS_G))
        bneck1 = s3d.cone("bottle_1_neck", 70, 60, d2=28)
        parts.append(s3d.material(s3d.at(bneck1, x=196, y=246, z=35, rx=90), *GLASS_G))
        # crushed beverage can tangent to carton_2's face
        can = s3d.cylinder("crushed_can", 76, 26)
        parts.append(s3d.material(s3d.at(can, x=452, y=100, z=0), *ALU))
    return s3d.assembly("litter_garbage_bag_split_spill", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/litter_garbage_bag_split_spill.glb")
