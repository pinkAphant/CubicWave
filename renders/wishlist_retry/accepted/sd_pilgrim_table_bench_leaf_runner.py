"""Rustic oak harvest dining bench with hairpin legs and autumn plaid throw."""
import sand3d as s3d

OAK = ("oak", "#70492A")
STEEL = ("steel", "#262A30")
FABRIC = ("fabric", "#C45224")

W, D, H = 1800, 420, 460


def build():
    parts = []
    # Thick 45 mm live-edge oak plank seat (z=415..460)
    seat = s3d.at(s3d.material(s3d.box("oak_plank_seat", W, D, 45), *OAK), z=415)
    parts.append(seat)

    # Angled steel hairpin legs (4 rods per leg, z=0..415)
    with s3d.facets(6):
        for sx in (-1, 1):
            for dx in (-32, 32):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"hairpin_{sx}_{dx}", 16, 415), *STEEL), x=sx * 720 + dx, y=-140, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"hairpin_top_{sx}", 16, 280), *STEEL), x=sx * 720 - 32, y=-140, z=405, rx=-90))

    # Folded autumn plaid throw draped over the seat
    throw = s3d.at(s3d.material(s3d.box("plaid_throw", 420, 360, 24), *FABRIC), x=320, y=0, z=460)
    parts.append(throw)

    return s3d.assembly("sd_pilgrim_table_bench_leaf_runner", *parts)
