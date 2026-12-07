"""Air-cooled flat-4 boxer engine with opposed finned cylinder jugs and top fan shroud (560x680x480 mm)."""
import sand3d as s3d

ALU = ("aluminium", "#9DA3A8")
SHROUD = ("painted_metal", "#2B2E32")
RUST = ("steel", "#6E442C")


def build():
    parts = []
    # Central split magnesium crankcase
    parts.append(s3d.at(s3d.material(s3d.box("crankcase", 340, 220, 215), *ALU), z=20))
    parts.append(s3d.material(s3d.box("sump_plate", 180, 180, 22), *SHROUD))
    # Opposed finned cylinder jugs (2 per side)
    with s3d.facets(14):
        for sx in (-85, 85):
            for side in (-1, 1):
                for k in range(5):
                    oy = side * (125 + k * 24)
                    parts.append(s3d.at(s3d.material(s3d.cylinder(f"fin_{sx}_{side}_{k}", 118, 12), *RUST), x=sx, y=oy, z=125, rx=90))
            parts.append(s3d.at(s3d.material(s3d.box(f"head_{sx}_l", 145, 68, 125), *ALU), x=sx, y=-270, z=65))
            parts.append(s3d.at(s3d.material(s3d.box(f"head_{sx}_r", 145, 68, 125), *ALU), x=sx, y=270, z=65))
        # Iconic upright doghouse cooling fan shroud
        parts.append(s3d.at(s3d.material(s3d.cylinder("fan_shroud", 280, 120), *SHROUD), x=-40, y=-60, z=330, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("generator", 105, 195), *ALU), x=-120, y=0, z=325, ry=90))
    asm = s3d.assembly("engine_block_flat4_boxer", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
