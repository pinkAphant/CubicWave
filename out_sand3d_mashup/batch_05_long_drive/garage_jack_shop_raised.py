"""Heavy grey aluminum racing floor jack with raised lift arm and knurled handle (1050x340x980 mm)."""
import sand3d as s3d

ALU = ("aluminium", "#A2A8AE")
BLUE = ("painted_metal", "#28588A")
RUBBER = ("rubber", "#222426")


def build():
    parts = []
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("front_roller", 78, 290), *ALU), x=-145, y=-235, z=39, ry=90))
        for sx in (-145, 145):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"rcast_{sx}", 62, 30), *RUBBER), x=sx, y=235, z=31, ry=90))
    for sx in (-142, 142):
        parts.append(s3d.at(s3d.material(s3d.box(f"plate_{sx}", 24, 560, 125), *BLUE), x=sx, z=30))
    # Raised lift arm at 32 deg + rubber saddle pad
    parts.append(s3d.at(s3d.material(s3d.box("arm", 115, 390, 48), *ALU), y=-35, z=215, rx=-32))
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pad", 125, 26), *RUBBER), y=-175, z=325))
        parts.append(s3d.at(s3d.material(s3d.cylinder("handle", 32, 920), *ALU), y=275, z=95, rx=-22))
    asm = s3d.assembly("garage_jack_shop_raised", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
