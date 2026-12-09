"""Carved Black Forest walnut chalet cuckoo clock with dial, weights, and bird door."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3822")
PINE = ("pine", "#C89B62")
BRASS = ("brass", "#D8A84E")
DARK = ("oak", "#2E1C10")


def build():
    parts = []
    # Lower walnut cabinet base seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("clock_base", 480, 280, 220), *WALNUT), z=0))
    # Upper walnut housing with carved bird door recess
    parts.append(s3d.at(s3d.material(s3d.box("clock_upper", 480, 280, 260), *WALNUT), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("bird_door", 110, 24, 130), *DARK), y=-142, z=290))
    parts.append(s3d.at(s3d.material(s3d.box("cuckoo_bird", 44, 24, 56), *BRASS), y=-146, z=330))

    # Stepped chalet gable roof (z=480..720)
    parts.append(s3d.at(s3d.material(s3d.box("gable_tier_1", 480, 280, 80), *WALNUT), z=480))
    parts.append(s3d.at(s3d.material(s3d.box("gable_tier_2", 360, 220, 80), *WALNUT), z=560))
    parts.append(s3d.at(s3d.material(s3d.box("gable_tier_3", 220, 160, 80), *WALNUT), z=640))

    # Carved wooden clock dial on front face
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("clock_dial", 160, 24), *PINE), y=-140, z=350, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("dial_bezel", 176, 16), *BRASS), y=-132, z=350, rx=90))
        # Hanging pine-cone weights on brass chains
        for wx in (-140, 140):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"weight_chain_{wx}", 12, 160), *BRASS), x=wx, y=-146, z=60))
            parts.append(s3d.at(s3d.material(s3d.cone(f"pinecone_weight_{wx}", 44, 76, d2=16), *WALNUT), x=wx, y=-146, z=0))

    return s3d.assembly("wf_euro_cuckoo_clock_facade", *parts)
