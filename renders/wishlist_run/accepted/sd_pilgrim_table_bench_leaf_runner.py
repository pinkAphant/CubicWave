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

    # Angled steel hairpin legs (4 rods per leg, 12 mm dia)
    for side, lx in [("left", -760), ("right", 760)]:
        for i, dx in enumerate((-24, 24)):
            rod = s3d.at(
                s3d.material(s3d.cylinder(f"hairpin_{side}_{i}", 12, 415), *STEEL),
                x=lx + dx,
                y=-120,
                z=0,
                rx=-12,
            )
            parts.append(rod)
        cross = s3d.at(
            s3d.material(s3d.box(f"hairpin_cross_{side}", 60, 240, 12), *STEEL),
            x=lx,
            y=0,
            z=403,
        )
        parts.append(cross)

    # Folded autumn plaid throw draped over the right end
    throw_main = s3d.at(s3d.material(s3d.box("plaid_throw_main", 340, 380, 18), *FABRIC), x=620, z=456)
    throw_fold = s3d.at(s3d.material(s3d.box("plaid_throw_fold", 340, 18, 120), *FABRIC), x=620, y=-190, z=340)
    parts.extend([throw_main, throw_fold])

    return s3d.assembly("sd_pilgrim_table_bench_leaf_runner", *parts)
