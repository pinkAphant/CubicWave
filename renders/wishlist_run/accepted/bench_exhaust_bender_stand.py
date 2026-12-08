"""Hydraulic exhaust-pipe bender machine seated at z=0."""
import sand3d as s3d

BLUE = ("painted_metal", "#2E5896")
DARK = ("steel", "#383C42")
LEVER = ("painted_metal", "#C83228")


def build():
    parts = []
    # Floor frame base (880 x 780 x 120)
    parts.append(s3d.at(s3d.material(s3d.box("base_frame", 880, 780, 120), *BLUE), z=0))
    # Twin upright columns
    parts.append(s3d.at(s3d.material(s3d.box("col_l", 120, 160, 1160), *BLUE), x=-320, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("col_r", 120, 160, 1160), *BLUE), x=320, z=120))
    # Top crossbeam
    parts.append(s3d.at(s3d.material(s3d.box("top_beam", 880, 180, 120), *BLUE), z=1160))
    # Horizontal hydraulic ram cylinder
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("hydraulic_ram", 96, 520), *DARK), x=-260, z=680, ry=90))
        # Rotary bending dies
        parts.append(s3d.at(s3d.material(s3d.cylinder("die_left", 140, 60), *DARK), x=-180, z=680, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("die_right", 140, 60), *DARK), x=120, z=680, ry=90))
    # Control lever
    parts.append(s3d.at(s3d.material(s3d.box("control_lever", 32, 32, 220), *LEVER), x=320, y=-100, z=760, rx=-25))
    asm = s3d.assembly("bench_exhaust_bender_stand", *parts)
    min_z = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-min_z) if abs(min_z) > 0.01 else asm
