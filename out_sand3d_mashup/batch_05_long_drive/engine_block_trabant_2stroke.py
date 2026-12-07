"""Compact air-cooled Trabant 2-stroke twin-cylinder finned engine block (340x250x310 mm)."""
import sand3d as s3d

ALU = ("aluminium", "#A6ACB2")
IRON = ("steel", "#584438")
STEEL = ("steel", "#404448")


def build():
    parts = []
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("crank_drum", 165, 240), *ALU), x=-120, z=85, ry=90))
        # Two upright finned cylinder barrels
        for cx in (-58, 58):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"barrel_{cx}", 92, 165), *IRON), x=cx, z=135))
            for fz in range(155, 295, 22):
                parts.append(s3d.at(s3d.material(s3d.box(f"fin_{cx}_{fz}", 112, 145, 8), *ALU), x=cx, z=fz))
        # Side intake carb boss & flywheel
        parts.append(s3d.at(s3d.material(s3d.cylinder("flywheel", 195, 28), *STEEL), x=125, z=100, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("exhaust_stub_l", 42, 65), *IRON), x=-58, y=-95, z=215, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("exhaust_stub_r", 42, 65), *IRON), x=58, y=-95, z=215, rx=90))
    asm = s3d.assembly("engine_block_trabant_2stroke", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
