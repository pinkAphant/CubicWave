"""Heavy tabletop brushed-steel angled cigar torch with safety trigger lock."""
import sand3d as s3d

STEEL = ("brushed_steel", "#788088")
GRIP = ("painted_metal", "#C43228")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Brushed-steel base plate seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("torch_base_plate", 78, 52, 12), *STEEL), z=0))
    # Red painted-metal grip block
    parts.append(s3d.at(s3d.material(s3d.box("torch_grip", 48, 34, 68), *GRIP), x=-8, z=12))
    # Angled steel torch head + oversized brass nozzle
    parts.append(s3d.at(s3d.material(s3d.box("torch_head", 44, 36, 42), *STEEL), x=12, z=80))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("oversized_nozzle", 24, 32), *BRASS), x=22, z=110, ry=35))
    # Safety trigger lock
    parts.append(s3d.at(s3d.material(s3d.box("safety_trigger_lock", 14, 16, 22), *BRASS), x=-28, z=48))
    asm = s3d.assembly("lighter_cigar_table_torch", *parts)
    min_z = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-min_z) if abs(min_z) > 0.01 else asm
