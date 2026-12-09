"""Rust C12 neon skin workbench t3 seated at z=0: matte black with glowing cyan and magenta trim."""
import sand3d as s3d

BLACK = ("painted_metal", "#1A1C22")
STEEL = ("steel", "#3A3F47")
CYAN = ("light", "#00F0FF")
MAGENTA = ("light", "#FF2A85")
WOOD = ("pine", "#B88C5A")


def build():
    parts = []
    # Four steel legs (70 x 70 x 860)
    for lx in (-735, 735):
        for ly in (-225, 225):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{lx}_{ly}", 70, 70, 860), *STEEL), x=lx, y=ly, z=0))
    # Lower shelf slab (1600 x 520 x 40) at z=220..260
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1600, 520, 40), *BLACK), z=220))
    # Main benchtop slab (1600 x 520 x 60) at z=860..920
    parts.append(s3d.at(s3d.material(s3d.box("benchtop", 1600, 520, 60), *BLACK), z=860))
    # Glowing cyan front edge trim strip (1600 x 20 x 20) at z=880..900
    parts.append(s3d.at(s3d.material(s3d.box("cyan_front_trim", 1600, 20, 20), *CYAN), y=-270, z=880))
    # Rear pegboard panel (1600 x 40 x 680) at z=920..1600
    parts.append(s3d.at(s3d.material(s3d.box("pegboard_back", 1600, 40, 680), *BLACK), y=240, z=920))
    # Magenta pegboard accent strip (1520 x 20 x 40) at z=1480..1520
    parts.append(s3d.at(s3d.material(s3d.box("magenta_peg_strip", 1520, 20, 40), *MAGENTA), y=210, z=1480))
    # Overhead lamp arm + glowing cyan bar (z=1520..1600)
    parts.append(s3d.at(s3d.material(s3d.box("lamp_arm", 40, 240, 40), *STEEL), x=-600, y=100, z=1520))
    parts.append(s3d.at(s3d.material(s3d.box("lamp_bar", 600, 80, 40), *CYAN), x=-300, y=-40, z=1520))
    # Bench vise on left front (180 x 160 x 160) at z=920..1080
    parts.append(s3d.at(s3d.material(s3d.box("vise_base", 180, 160, 120), *STEEL), x=-620, y=-140, z=920))
    parts.append(s3d.at(s3d.material(s3d.box("vise_jaw", 180, 60, 100), *STEEL), x=-620, y=-220, z=980))
    # Wooden tool rack block on right (240 x 120 x 120) at z=920..1040
    parts.append(s3d.at(s3d.material(s3d.box("tool_rack", 240, 120, 120), *WOOD), x=600, y=140, z=920))
    return s3d.assembly("c12_neon_workbench_t3", *parts)
