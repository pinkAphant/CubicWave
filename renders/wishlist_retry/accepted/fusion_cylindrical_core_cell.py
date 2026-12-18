"""Fallout-style cylindrical micro-fusion core cell with copper fins and plasma ring."""
import sand3d as s3d

YELLOW = ("painted_metal", "#C89A28")
BLACK = ("painted_metal", "#22252A")
COPPER = ("copper", "#C67B48")
STEEL = ("steel", "#45494E")
PLASMA = ("light", "#44DDFF")


def build():
    parts = []
    with s3d.facets(18):
        # Base flange (260 dia x 32)
        base = s3d.at(s3d.material(s3d.cylinder("base_flange", 260, 32), *BLACK), z=0)
        # Lower yellow cell body (220 dia x 180)
        lower = s3d.at(s3d.material(s3d.cylinder("lower_cell_body", 220, 180), *YELLOW), z=32)
        # Glowing plasma ring (236 dia x 24)
        plasma = s3d.at(s3d.material(s3d.cylinder("plasma_ring", 236, 24), *PLASMA), z=212)
        # Upper yellow cell body (220 dia x 140)
        upper = s3d.at(s3d.material(s3d.cylinder("upper_cell_body", 220, 140), *YELLOW), z=236)
        # Top steel bayonet cap (240 dia x 44)
        cap = s3d.at(s3d.material(s3d.cylinder("bayonet_cap", 240, 44), *STEEL), z=376)
        parts.extend([base, lower, plasma, upper, cap])

    # 4 copper cooling fins (260 x 260 x 120)
    for i in range(4):
        fin = s3d.at(
            s3d.material(s3d.box(f"copper_fin_{i}", 260, 260, 12), *COPPER),
            z=120 + i * 22,
        )
        parts.append(fin)

    return s3d.assembly("fusion_cylindrical_core_cell", *parts)
