"""Heavy tabletop brushed-steel angled cigar torch with safety trigger lock."""
import sand3d as s3d

STEEL = ("brushed_steel", "#788088")
RED_GRIP = ("painted_metal", "#C43228")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Heavy brushed-steel base plate seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("torch_base_plate", 78, 52, 14), *STEEL), z=0))

    # Red painted-metal grip block
    parts.append(s3d.at(s3d.material(s3d.box("red_grip_block", 48, 34, 56), *RED_GRIP), x=-8, z=14))

    # Angled brushed-steel torch head + oversized brass nozzle
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("torch_head", 34, 48), *STEEL), x=12, z=70, ry=35))
        parts.append(s3d.at(s3d.material(s3d.cone("oversized_nozzle", 22, 34, d2=12), *BRASS), x=32, z=96, ry=35))

    # Safety trigger lock
    parts.append(s3d.at(s3d.material(s3d.box("safety_trigger_lock", 14, 16, 22), *BRASS), x=-24, z=42))

    return s3d.assembly("lighter_cigar_table_torch", *parts)
