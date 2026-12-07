"""Improvised vertical-axis Savonius desert wind generator made from split oil-drum halves (1050x1050x2750 mm)."""
import sand3d as s3d

DRUM_BLU = ("painted_metal", "#2E5678")
DRUM_RED = ("painted_metal", "#963428")
STEEL = ("steel", "#52565A")


def build():
    parts = []
    # 3-leg steel tripod base
    for ang in (0, 120, 240):
        parts.append(s3d.at(s3d.material(s3d.box(f"leg_{ang}", 56, 56, 1380), *STEEL), x=360, z=0, rz=ang, ry=-15))
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("gen_pod", 260, 240), *STEEL), z=1240))
        parts.append(s3d.at(s3d.material(s3d.cylinder("shaft", 48, 1360), *STEEL), z=1380))
        # Two tiers of offset split-drum Savonius scoops
        for tz, rot, mat in ((1480, 0, DRUM_BLU), (2120, 90, DRUM_RED)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"disc_b_{tz}", 740, 16), *STEEL), z=tz))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"disc_t_{tz}", 740, 16), *STEEL), z=tz + 580))
            parts.append(s3d.at(s3d.material(s3d.tube(f"scoop_a_{tz}", 380, 340, 565), *mat), x=-140, z=tz + 16, rz=rot))
            parts.append(s3d.at(s3d.material(s3d.tube(f"scoop_b_{tz}", 380, 340, 565), *mat), x=140, z=tz + 16, rz=rot))
    asm = s3d.assembly("desert_windmill_savonius_drum", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
