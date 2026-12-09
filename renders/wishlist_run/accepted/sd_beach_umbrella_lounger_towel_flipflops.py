"""Poolside Adirondack sun lounger with draped star-print towel and flip-flops."""
import sand3d as s3d

PLASTIC = ("plastic", "#F4F0EA")
TOWEL = ("fabric", "#2452B8")
RUBBER = ("rubber", "#D82228")


def build():
    parts = []
    # Poolside Adirondack chaise seated at z=0
    for sx in (-320, 320):
        for sy in (-820, 820):
            parts.append(s3d.at(s3d.material(s3d.box(f"chaise_leg_{sx}_{sy}", 44, 44, 280), *PLASTIC), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("chaise_frame", 680, 1860, 56), *PLASTIC), z=280))
    for i in range(6):
        parts.append(s3d.at(s3d.material(s3d.box(f"chaise_slat_{i}", 620, 120, 24), *PLASTIC), y=-720 + i * 145, z=336))
    parts.append(s3d.at(s3d.material(s3d.box("chaise_backrest", 620, 48, 520), *PLASTIC), y=780, z=336, rx=-22))

    # Draped star-print beach towel
    parts.append(s3d.at(s3d.material(s3d.box("beach_towel", 560, 1100, 18), *TOWEL), y=-220, z=360))
    with s3d.facets(6):
        for i, (tx, ty) in enumerate(((-120, -420), (80, -120), (-60, 180), (110, -280))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"towel_star_{i}", 64, 10), *PLASTIC), x=tx, y=ty, z=378))

    # Pair of rubber flip-flops
    with s3d.facets(8):
        for i, fx in enumerate((-180, -60)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"flipflop_sole_{i}", 110, 20), *RUBBER), x=fx, y=-820, z=0))
            parts.append(s3d.at(s3d.material(s3d.box(f"flipflop_strap_{i}", 64, 18, 14), *RUBBER), x=fx, y=-840, z=20))

    return s3d.assembly("sd_beach_umbrella_lounger_towel_flipflops", *parts)
