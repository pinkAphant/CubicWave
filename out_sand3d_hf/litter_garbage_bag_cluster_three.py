"""litter_garbage_bag_cluster_three — 1080x860x740 mm alley heap of three tied garbage bags.

Two heavy lumpy black glossy_plastic bags seated side by side at z=0 bridged by a slumped
lump, and a smaller off-white plastic tied bag wedged leaning on top between them to
z=740. Each bag shows faceted rubbish lumps, cinched necks, and twisted tie ears.
Dynamic physics prop (18 kg). Materials: glossy_plastic, plastic.
"""
import sand3d as s3d

BLACK = ("glossy_plastic", "#232326")
BLACK2 = ("glossy_plastic", "#2e2e33")
WHITE = ("plastic", "#ddd8c8")
TIE = ("plastic", "#8a2a2e")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "bag_a_body",
    "mass_kg": {"bag_a_body": 18.0},
    "root_extras": {"propRole": "litter_garbage_bag_cluster", "socketType": "prop",
                    "contactDots": []},
}


def build():
    parts = []
    with s3d.facets(8):
        # two heavy black bags side by side
        bag_a = s3d.sphere("bag_a_body", 540)
        parts.append(s3d.material(s3d.at(bag_a, x=-275, y=-100, z=0), *BLACK))
        bag_b = s3d.sphere("bag_b_body", 520)
        parts.append(s3d.material(s3d.at(bag_b, x=275, y=120, z=0), *BLACK))
        # slumped lump bridging the two bags
        bridge = s3d.box("slump_bridge_lump", 200, 200, 160)
        parts.append(s3d.material(s3d.at(bridge, x=20, y=0, z=0, rz=10), *BLACK2))
        # rubbish lumps on the black bags (define the 860mm Y spread)
        lump_a = s3d.box("bag_a_lump", 180, 180, 180)
        parts.append(s3d.material(s3d.at(lump_a, x=-380, y=-320, z=60, rz=15), *BLACK2))
        lump_b = s3d.box("bag_b_lump", 160, 160, 160)
        parts.append(s3d.material(s3d.at(lump_b, x=350, y=328, z=80, rz=-20), *BLACK2))
        # black bag cinch necks, ties and ears
        for tag, x, y, top in (("bag_a", -275, -100, 540), ("bag_b", 275, 120, 520)):
            neck = s3d.cone(f"{tag}_neck", 170, 70, d2=90)
            parts.append(s3d.material(s3d.at(neck, x=x, y=y, z=top - 60), *BLACK))
            tie = s3d.torus(f"{tag}_tie", 96, 26)
            parts.append(s3d.material(s3d.at(tie, x=x, y=y, z=top + 4), *TIE))
            for sx in (-1, 1):
                ear = s3d.cone(f"{tag}_ear_{'l' if sx < 0 else 'r'}", 100, 80, d2=44)
                parts.append(s3d.material(
                    s3d.at(ear, x=x + sx * 45, y=y, z=top + 8, rx=-sx * 14), *BLACK))
        # smaller off-white bag wedged on top between them
        bag_c = s3d.sphere("bag_c_body", 340)
        parts.append(s3d.material(s3d.at(bag_c, x=0, y=-60, z=330), *WHITE))
        neck_c = s3d.cone("bag_c_neck", 110, 44, d2=60)
        parts.append(s3d.material(s3d.at(neck_c, x=0, y=-60, z=648), *WHITE))
        tie_c = s3d.torus("bag_c_tie", 60, 20)
        parts.append(s3d.material(s3d.at(tie_c, x=0, y=-60, z=690), *TIE))
        for sx in (-1, 1):
            ear = s3d.cone(f"bag_c_ear_{'l' if sx < 0 else 'r'}", 70, 36, d2=30)
            parts.append(s3d.material(
                s3d.at(ear, x=sx * 25, y=-60, z=700, rx=-sx * 12), *WHITE))
    return s3d.assembly("litter_garbage_bag_cluster_three", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/litter_garbage_bag_cluster_three.glb")
