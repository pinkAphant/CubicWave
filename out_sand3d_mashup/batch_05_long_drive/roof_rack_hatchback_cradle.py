"""Compact hatchback roof rack with integrated rear jerrycan holder cradle (1040x980x210 mm)."""
import sand3d as s3d

DARK_STEEL = ("steel", "#3A3E42")
RUST = ("steel", "#75442A")


def build():
    parts = []
    for sx in (-480, 480):
        for sy in (-340, 340):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 22, 24, 92), *DARK_STEEL), x=sx, y=sy, z=0))
    for rz in (92, 170):
        parts.append(s3d.at(s3d.material(s3d.box(f"rf_{rz}", 1020, 18, 18), *DARK_STEEL), y=-480, z=rz))
        parts.append(s3d.at(s3d.material(s3d.box(f"rb_{rz}", 1020, 18, 18), *DARK_STEEL), y=480, z=rz))
        parts.append(s3d.at(s3d.material(s3d.box(f"rl_{rz}", 18, 980, 18), *DARK_STEEL), x=-500, z=rz))
        parts.append(s3d.at(s3d.material(s3d.box(f"rr_{rz}", 18, 980, 18), *DARK_STEEL), x=500, z=rz))
    for cy in (-300, -100, 100, 300):
        parts.append(s3d.at(s3d.material(s3d.box(f"bar_{cy}", 990, 18, 14), *DARK_STEEL), y=cy, z=92))
    # Welded jerrycan cradle box in rear corner
    parts.append(s3d.at(s3d.material(s3d.box("cradle_div", 16, 220, 115), *RUST), x=120, y=365, z=95))
    parts.append(s3d.at(s3d.material(s3d.box("cradle_front", 380, 16, 115), *RUST), x=310, y=260, z=95))
    asm = s3d.assembly("roof_rack_hatchback_cradle", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
