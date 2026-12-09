"""Floor-standing resistance spot-welder pedestal with foot treadle and copper electrode arms."""
import sand3d as s3d

PAINTED = ("painted_metal", "#4A5866")
STEEL = ("steel", "#383C40")
COPPER = ("copper", "#C67B48")


def build():
    parts = []
    # Base plate seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_base", 460, 780, 40), *STEEL), z=0))
    # Foot-treadle pedal
    parts.append(s3d.at(s3d.material(s3d.box("foot_treadle", 220, 260, 24), *STEEL), y=-220, z=40))
    # Steel column
    parts.append(s3d.at(s3d.material(s3d.box("welder_column", 180, 220, 1020), *PAINTED), y=120, z=40))
    # Control head box
    parts.append(s3d.at(s3d.material(s3d.box("control_head", 260, 280, 220), *PAINTED), y=120, z=1060))
    # Twin protruding water-cooled copper electrode arms
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("electrode_arm_l", 36, 320), *COPPER), x=-90, y=-20, z=1120, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("electrode_arm_r", 36, 320), *COPPER), x=90, y=-20, z=1120, rx=90))
    asm = s3d.assembly("welding_spot_pedestal", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
