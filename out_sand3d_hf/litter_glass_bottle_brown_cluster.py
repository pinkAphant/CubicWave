"""litter_glass_bottle_brown_cluster — 320x280x240 mm street-corner amber bottle cluster.

Three amber-brown faceted glass bottles (one upright, two tipped on their sides crossing
at the curb) with tapered shoulders, necks, brass lip rings, and birch paper band labels;
every bottle touches its neighbour and z=0. Dynamic physics prop (1.5 kg).
Materials: glass, birch, brass.
"""
import sand3d as s3d

GLASS = ("glass", "#6b3a14")
LABEL = ("birch", "#e2d4ae")
BRASS = ("brass", "#c8a44a")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "bottle_up_body",
    "mass_kg": {"bottle_up_body": 1.5},
    "root_extras": {"propRole": "litter_bottle_cluster", "socketType": "prop",
                    "contactDots": []},
}


def build():
    parts = []
    with s3d.facets(6):
        # upright bottle
        parts.append(s3d.material(s3d.at(s3d.cylinder("bottle_up_body", 76, 130), x=128, y=60, z=0), *GLASS))
        parts.append(s3d.material(s3d.at(s3d.cone("bottle_up_shoulder", 76, 40, d2=30), x=128, y=60, z=130), *GLASS))
        parts.append(s3d.material(s3d.at(s3d.cylinder("bottle_up_neck", 30, 58), x=128, y=60, z=170), *GLASS))
        parts.append(s3d.material(s3d.at(s3d.cylinder("bottle_up_lip", 38, 12), x=128, y=60, z=228), *BRASS))
        parts.append(s3d.material(s3d.at(s3d.cylinder("bottle_up_label_band", 78, 45), x=128, y=60, z=42), *LABEL))
        # bottle A lying along -Y (axis height 39)
        parts.append(s3d.material(s3d.at(s3d.cylinder("bottle_a_body", 76, 130), x=60, y=165, z=39, rx=90), *GLASS))
        parts.append(s3d.material(s3d.at(s3d.cone("bottle_a_shoulder", 76, 40, d2=30), x=60, y=35, z=39, rx=90), *GLASS))
        parts.append(s3d.material(s3d.at(s3d.cylinder("bottle_a_neck", 30, 55), x=60, y=-5, z=39, rx=90), *GLASS))
        parts.append(s3d.material(s3d.at(s3d.cylinder("bottle_a_lip", 38, 12), x=60, y=-60, z=39, rx=90), *BRASS))
        parts.append(s3d.material(s3d.at(s3d.cylinder("bottle_a_label_band", 78, 45), x=60, y=145, z=39, rx=90), *LABEL))
        # bottle B lying along +X, its neck crossing under bottle A's lip
        parts.append(s3d.material(s3d.at(s3d.cylinder("bottle_b_body", 76, 140), x=-153, y=-82, z=39, ry=90), *GLASS))
        parts.append(s3d.material(s3d.at(s3d.cone("bottle_b_shoulder", 76, 40, d2=30), x=-13, y=-82, z=39, ry=90), *GLASS))
        parts.append(s3d.material(s3d.at(s3d.cylinder("bottle_b_neck", 30, 55), x=27, y=-82, z=39, ry=90), *GLASS))
        parts.append(s3d.material(s3d.at(s3d.cylinder("bottle_b_lip", 38, 12), x=82, y=-82, z=39, ry=90), *BRASS))
        parts.append(s3d.material(s3d.at(s3d.cylinder("bottle_b_label_band", 78, 45), x=-133, y=-82, z=39, ry=90), *LABEL))
    return s3d.assembly("litter_glass_bottle_brown_cluster", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/litter_glass_bottle_brown_cluster.glb")
