"""Vintage VW/Trabant chrome-hoop roof rack with 7 weathered oak deck slats (1160x1040x185 mm)."""
import sand3d as s3d

CHROME = ("chrome", "#C6CDD4")
OAK = ("oak", "#8A6238")


def build():
    parts = []
    for sx in (-540, 540):
        for sy in (-360, 360):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 20, 26, 95), *CHROME), x=sx, y=sy, z=0))
    # Side chrome hoops
    for sx in (-540, 540):
        parts.append(s3d.at(s3d.material(s3d.box(f"hoop_b_{sx}", 18, 1020, 18), *CHROME), x=sx, z=95))
        parts.append(s3d.at(s3d.material(s3d.box(f"hoop_t_{sx}", 18, 960, 18), *CHROME), x=sx, z=168))
        for sy in (-480, 480):
            parts.append(s3d.at(s3d.material(s3d.box(f"hoop_p_{sx}_{sy}", 18, 18, 82), *CHROME), x=sx, y=sy, z=98))
    # Cross support rails + 7 oak slats
    for sy in (-420, 0, 420):
        parts.append(s3d.at(s3d.material(s3d.box(f"xbar_{sy}", 1080, 20, 14), *CHROME), y=sy, z=92))
    for i in range(7):
        sx = -420 + i * 140
        parts.append(s3d.at(s3d.material(s3d.box(f"oak_slat_{i}", 62, 980, 18), *OAK), x=sx, z=106))
    asm = s3d.assembly("roof_rack_vintage_wood_slat", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
