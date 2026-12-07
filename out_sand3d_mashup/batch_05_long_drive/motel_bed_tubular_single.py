"""Classic rusted 1960s tubular-steel motel single bed with stained mattress and pillow (1020x2040x980 mm)."""
import sand3d as s3d

RUST_PIPE = ("steel", "#6D4128")
MATTRESS = ("fabric", "#BEB49C")
PILLOW = ("fabric", "#D4CCBC")


def build():
    parts = []
    # 4 tubular corner posts (taller at headboard)
    for sx in (-485, 485):
        parts.append(s3d.at(s3d.material(s3d.box(f"hp_{sx}", 42, 42, 980), *RUST_PIPE), x=sx, y=995, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"fp_{sx}", 42, 42, 720), *RUST_PIPE), x=sx, y=-995, z=0))
    # Headboard & footboard rails + vertical spindles
    parts.append(s3d.at(s3d.material(s3d.box("head_top", 1010, 42, 42), *RUST_PIPE), y=995, z=938))
    parts.append(s3d.at(s3d.material(s3d.box("foot_top", 1010, 42, 42), *RUST_PIPE), y=-995, z=678))
    for bx in (-320, -160, 0, 160, 320):
        parts.append(s3d.at(s3d.material(s3d.box(f"hsp_{bx}", 18, 18, 560), *RUST_PIPE), x=bx, y=995, z=380))
        parts.append(s3d.at(s3d.material(s3d.box(f"fsp_{bx}", 18, 18, 300), *RUST_PIPE), x=bx, y=-995, z=380))
    # Side rails + spring frame + stained mattress + flat pillow
    for sx in (-485, 485):
        parts.append(s3d.at(s3d.material(s3d.box(f"srail_{sx}", 36, 1990, 52), *RUST_PIPE), x=sx, z=330))
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("mattress", 940, 1920, 195), *MATTRESS), 26), z=380))
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("pillow", 620, 380, 110), *PILLOW), 32), y=690, z=570))
    asm = s3d.assembly("motel_bed_tubular_single", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
