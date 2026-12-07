"""Wasteland wood-burning rocket stove welded from square steel tubing with angled feed chute (360x280x480 mm)."""
import sand3d as s3d

STEEL = ("steel", "#4A4642")
RUST = ("steel", "#704228")


def build():
    parts = []
    # Tripod steel base plate & feet
    parts.append(s3d.material(s3d.box("base_plate", 280, 280, 14), *RUST))
    # Vertical combustion chimney tube
    parts.append(s3d.at(s3d.material(s3d.box("chimney", 115, 115, 430), *STEEL), x=-35, z=14))
    # Angled 45-degree stick feed chute
    parts.append(s3d.at(s3d.material(s3d.box("feed_chute", 105, 105, 240), *RUST), x=105, z=95, ry=-45))
    # Lower ash cleanout door
    parts.append(s3d.at(s3d.material(s3d.box("ash_chute", 110, 95, 75), *STEEL), x=55, z=14))
    # 4 welded pot support prongs on top
    for ang in (0, 90, 180, 270):
        parts.append(s3d.at(s3d.material(s3d.box(f"prong_{ang}", 95, 16, 32), *STEEL), x=-35 + 45, z=444, rz=ang))
    asm = s3d.assembly("camping_stove_rocket_welded", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
