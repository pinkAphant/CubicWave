"""Mardi Gras King Rex jester parade float seated at z=0 (2900x1300x2550 mm)."""
import sand3d as s3d

PURPLE = ("painted_metal", "#6E2585")
GOLD = ("painted_metal", "#E8B923")
GREEN = ("painted_metal", "#1E8A4C")
RED = ("painted_metal", "#C9342C")
WHITE = ("painted_metal", "#F2EFE6")


def build():
    parts = []
    # Scalloped chassis (2900 x 1300 x 300)
    chassis = s3d.at(s3d.material(s3d.box("float_chassis", 2900, 1300, 300), *PURPLE), z=0)
    parts.append(chassis)
    for i, sx in enumerate((-1, 1)):
        for j, sy in enumerate((-1, 1)):
            scallop = s3d.at(s3d.material(s3d.box(f"scallop_{i}_{j}", 220, 220, 120), *GOLD), x=sx * 1340, y=sy * 540, z=180)
            parts.append(scallop)

    # Golden jester throne (2100 mm wide)
    throne = s3d.at(s3d.material(s3d.box("jester_throne", 2100, 900, 420), *GOLD), z=300)
    parts.append(throne)
    back = s3d.at(s3d.material(s3d.box("throne_back", 2100, 200, 900), *PURPLE), y=350, z=720)
    parts.append(back)
    for i, sx in enumerate((-1, 1)):
        arm = s3d.at(s3d.material(s3d.box(f"throne_arm_{i}", 200, 700, 500), *GOLD), x=sx * 950, z=720)
        parts.append(arm)

    # Mask arches rising to z=2550
    with s3d.facets(8):
        for i, sx in enumerate((-1, 1)):
            arch = s3d.at(s3d.material(s3d.torus(f"mask_arch_{i}", 1100, 120), *GOLD), x=sx * 650, z=1400, rx=90)
            parts.append(arch)
            cap = s3d.at(s3d.material(s3d.sphere(f"jester_cap_{i}", 340), *(GREEN if i == 0 else RED)), x=sx * 650, z=2210)
            parts.append(cap)
            bell = s3d.at(s3d.material(s3d.sphere(f"cap_bell_{i}", 140), *GOLD), x=sx * 650, z=2410)
            parts.append(bell)

    # Crown finial on throne back
    crown = s3d.at(s3d.material(s3d.box("throne_crown", 500, 160, 300), *GOLD), y=350, z=1620)
    parts.append(crown)
    for i, sx in enumerate((-1, 0, 1)):
        spike = s3d.at(s3d.material(s3d.cone(f"crown_spike_{i}", 120, 330), *GOLD), x=sx * 180, y=350, z=1920)
        parts.append(spike)

    return s3d.assembly("wf_carnival_float_jester_king", *parts)
