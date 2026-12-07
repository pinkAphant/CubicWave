"""Footed cast-iron charcoal hibachi desert grill with wooden handles and slatted grate (460x260x215 mm)."""
import sand3d as s3d

IRON = ("steel", "#2C2E32")
OAK = ("oak", "#8A5E36")


def build():
    parts = []
    for sx in (-165, 165):
        for sy in (-88, 88):
            parts.append(s3d.at(s3d.material(s3d.box(f"foot_{sx}_{sy}", 28, 28, 42), *IRON), x=sx, y=sy, z=0))
    box_outer = s3d.at(s3d.material(s3d.box("bowl", 410, 240, 148), *IRON), z=42)
    parts.append(s3d.cut(box_outer, s3d.at(s3d.box("bowl_in", 360, 195, 130), z=72)))
    # Wooden side carry handles
    for sx in (-225, 225):
        parts.append(s3d.at(s3d.material(s3d.box(f"handle_{sx}", 34, 145, 24), *OAK), x=sx, z=125))
    # Slatted cooking grate bars
    for gy in range(-85, 86, 34):
        parts.append(s3d.at(s3d.material(s3d.box(f"grate_{gy}", 390, 12, 16), *IRON), y=gy, z=190))
    asm = s3d.assembly("camping_stove_castiron_hibachi", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
