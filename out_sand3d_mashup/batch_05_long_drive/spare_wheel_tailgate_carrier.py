"""Tubular steel tailgate spare-tire carrier bracket with mounted desert wheel (650x340x730 mm)."""
import sand3d as s3d

TIRE = ("rubber", "#222426")
RIM = ("painted_metal", "#6C5340")
TUBE_STEEL = ("steel", "#383B3F")


def build():
    parts = []
    # Base hinge post and tubular A-arm carrier
    parts.append(s3d.at(s3d.material(s3d.box("base_plate", 280, 240, 20), *TUBE_STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("hinge_post", 50, 50, 430), *TUBE_STEEL), x=-110, y=-80, z=20))
    parts.append(s3d.at(s3d.material(s3d.box("swing_arm_l", 260, 40, 40), *TUBE_STEEL), x=0, y=-80, z=210))
    parts.append(s3d.at(s3d.material(s3d.box("swing_arm_u", 240, 36, 36), *TUBE_STEEL), x=-10, y=-80, z=390))
    parts.append(s3d.at(s3d.material(s3d.box("mount_stalk", 55, 130, 55), *TUBE_STEEL), x=35, y=-20, z=380))
    # Mounted wheel standing clear above base
    with s3d.facets(22):
        parts.append(s3d.at(s3d.material(s3d.tube("carrier_tire", 630, 370, 210), *TIRE), x=35, y=155, z=415, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("carrier_rim", 376, 175), *RIM), x=35, y=138, z=415, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_cap", 96, 40), *TUBE_STEEL), x=35, y=170, z=415, rx=90))
    asm = s3d.assembly("spare_wheel_tailgate_carrier", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
