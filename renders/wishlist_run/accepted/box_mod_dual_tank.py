"""Experimental dual-tank mixer box mod seated at z=0 with twin side-by-side glass tanks, blend dial, and Y-merged chrome mouthpiece."""
import sand3d as s3d

SLATE = ("painted_metal", "#424C56")
GLASS = ("glass", "#D4EEF4")
CHROME = ("chrome", "#C0C8D0")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Main box mod chassis (66 x 30 x 96 at z=0)
    parts.append(s3d.at(s3d.material(s3d.box("mod_chassis", 66, 30, 96), *SLATE), z=0))
    # Twin side-by-side glass tanks on top (z=96..136)
    with s3d.facets(8):
        for tx in (-16, 16):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tank_glass_{tx}", 26, 32), *GLASS), x=tx, z=96))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tank_cap_{tx}", 28, 8), *CHROME), x=tx, z=128))
    # Blend dial on front face (-Y)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("blend_dial", 18, 10), *BRASS), x=0, y=-15, z=48, rx=90))
    # Y-merged chrome mouthpiece on top
    parts.append(s3d.at(s3d.material(s3d.box("mouthpiece_stem", 14, 14, 12), *CHROME), x=0, z=96))
    parts.append(s3d.at(s3d.material(s3d.box("mouthpiece_y", 34, 14, 10), *CHROME), x=0, z=108))
    asm = s3d.assembly("box_mod_dual_tank", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
