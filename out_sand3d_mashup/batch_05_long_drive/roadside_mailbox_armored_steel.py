"""Heavy welded steel-plate anti-vandal desert mailbox on thick I-beam post (290x540x1320 mm)."""
import sand3d as s3d

PLATE = ("steel", "#45494E")
RUST = ("steel", "#704228")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("base_plate", 260, 260, 20), *PLATE))
    parts.append(s3d.at(s3d.material(s3d.box("ibeam_web", 24, 120, 1040), *PLATE), z=20))
    parts.append(s3d.at(s3d.material(s3d.box("ibeam_f1", 110, 18, 1040), *PLATE), y=-55, z=20))
    parts.append(s3d.at(s3d.material(s3d.box("ibeam_f2", 110, 18, 1040), *PLATE), y=55, z=20))
    # Thick welded vault-style mailbox + sloped roof overhang
    parts.append(s3d.at(s3d.material(s3d.box("vault_box", 260, 520, 240), *PLATE), z=1060))
    parts.append(s3d.at(s3d.material(s3d.box("roof_plate", 290, 550, 18), *RUST), z=1300, rx=4))
    parts.append(s3d.at(s3d.material(s3d.box("door_handle", 80, 32, 24), *RUST), y=-274, z=1180))
    asm = s3d.assembly("roadside_mailbox_armored_steel", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
