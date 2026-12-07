"""tree_trunk_pillar_3x3 — massive old-growth 12-gon oak/pine tree trunk pillar (3000 x 3000 x 3000).

1400 mm diameter 12-gon trunk core ('trunk_core', Z in [0, 3000], warm bark #5c4028)
with 4 flared root/branch buttress knees reaching exact X in [-1500, +1500] and
Y in [-1500, +1500], diagonal timber knee-braces (#8b5e3c) at the crown
(Z in [2200, 3000]) supporting an upper found_treehouse_deck_3x3 at Z = 3000,
and climbing cleats/rungs nailed up the trunk ('climbing_cleats', 'spike_heads',
'bark_burls', 'crown_collar' in no_collider).
"""
import math

import sand3d as s3d

W, D, H = 3000, 3000, 3000
TRUNK_R = 700.0  # d = 1400 mm

BARK_MAT = ("oak", "#5c4028")
ROOT_MAT = ("oak", "#4e3520")
HEART_MAT = ("pine", "#9c7448")
BRACE_MAT = ("walnut", "#8b5e3c")
CLEAT_MAT = ("pine", "#a97d4d")
IRON_MAT = ("painted_metal", "#3b3530")

PIECE_META = {
    "no_collider": [
        "climbing_cleats",
        "spike_heads",
        "bark_burls",
        "heart_knots",
        "crown_collar",
    ],
}


def _poly12(r):
    return [
        (
            r * math.cos(math.radians(15.0 + 30.0 * k)),
            r * math.sin(math.radians(15.0 + 30.0 * k)),
        )
        for k in range(12)
    ]


def _trunk_core():
    """1400 mm diameter 12-gon old-growth trunk core (Z in [0, 3000], warm bark #5c4028)."""
    pts = _poly12(TRUNK_R)
    return s3d.material(s3d.extrude("trunk_core", s3d.poly(pts), H), *BARK_MAT)


def _root_buttresses():
    """4 flared root/branch buttress knees reaching exact X = +/-1500 and Y = +/-1500 at Z = 0."""
    # Non-overlapping layered cross-buttresses in Z tiers so boolean union stays low-tri
    roots = s3d.material(
        s3d.at(s3d.box("root_buttresses", 3000, 340, 220), x=0, y=0, z=0),
        *ROOT_MAT,
    )
    parts = [
        # North/South base root spurs (split outside Y = +/-172 to avoid co-planar overlap)
        s3d.at(s3d.box("ns_low_n", 340, 1326, 220), x=0, y=+837, z=0),
        s3d.at(s3d.box("ns_low_s", 340, 1326, 220), x=0, y=-837, z=0),
        # Tier 2 root flare (Z in [222, 460])
        s3d.at(s3d.box("ew_mid", 2520, 300, 238), x=0, y=0, z=222),
        s3d.at(s3d.box("ns_mid_n", 300, 1106, 238), x=0, y=+707, z=222),
        s3d.at(s3d.box("ns_mid_s", 300, 1106, 238), x=0, y=-707, z=222),
        # Tier 3 root flare (Z in [462, 740])
        s3d.at(s3d.box("ew_hi", 2040, 260, 278), x=0, y=0, z=462),
        s3d.at(s3d.box("ns_hi_n", 260, 886, 278), x=0, y=+577, z=462),
        s3d.at(s3d.box("ns_hi_s", 260, 886, 278), x=0, y=-577, z=462),
        # Tier 4 root crest into trunk (Z in [742, 1020])
        s3d.at(s3d.box("ew_crest", 1680, 220, 278), x=0, y=0, z=742),
        s3d.at(s3d.box("ns_crest_n", 220, 726, 278), x=0, y=+477, z=742),
        s3d.at(s3d.box("ns_crest_s", 220, 726, 278), x=0, y=-477, z=742),
    ]
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(
                s3d.at(s3d.box("diag_root", 440, 440, 320),
                       x=sx * 590, y=sy * 590, z=0)
            )
    for p in parts:
        roots = s3d.join(roots, s3d.material(p, *ROOT_MAT))
    return roots


def _knee_braces():
    """Diagonal timber knee-braces (#8b5e3c) at Z in [2200, 3000] supporting upper deck at Z = 3000."""
    braces = s3d.material(
        s3d.at(s3d.box("knee_braces", 3000, 240, 180), x=0, y=0, z=2820),
        *BRACE_MAT,
    )
    parts = [
        # Cross capital arms along +/-Y at Z in [2820, 3000] (split outside Y = +/-124)
        s3d.at(s3d.box("cap_n", 240, 1376, 180), x=0, y=+812, z=2820),
        s3d.at(s3d.box("cap_s", 240, 1376, 180), x=0, y=-812, z=2820),
        # Stepped diagonal knee corbels descending from Z = 2818 down to Z = 2200
        s3d.at(s3d.box("kb_ew_1", 2640, 200, 200), x=0, y=0, z=2618),
        s3d.at(s3d.box("kb_ns_1n", 200, 1216, 200), x=0, y=+712, z=2618),
        s3d.at(s3d.box("kb_ns_1s", 200, 1216, 200), x=0, y=-712, z=2618),
        s3d.at(s3d.box("kb_ew_2", 2180, 200, 206), x=0, y=0, z=2410),
        s3d.at(s3d.box("kb_ns_2n", 200, 986, 206), x=0, y=+597, z=2410),
        s3d.at(s3d.box("kb_ns_2s", 200, 986, 206), x=0, y=-597, z=2410),
        s3d.at(s3d.box("kb_ew_3", 1720, 200, 208), x=0, y=0, z=2200),
        s3d.at(s3d.box("kb_ns_3n", 200, 756, 208), x=0, y=+482, z=2200),
        s3d.at(s3d.box("kb_ns_3s", 200, 756, 208), x=0, y=-482, z=2200),
    ]
    for p in parts:
        braces = s3d.join(braces, s3d.material(p, *BRACE_MAT))
    return braces


def _crown_collar():
    """Iron tie-band collar & corner bolt plates at Z = 2040..2190 around the upper trunk."""
    collar = None
    for sx in (-1, 1):
        for sy in (-1, 1):
            p = s3d.material(
                s3d.at(
                    s3d.box("crown_collar" if collar is None else "tie_plate", 180, 180, 150),
                    x=sx * 540, y=sy * 540, z=2040,
                ),
                *IRON_MAT,
            )
            collar = p if collar is None else s3d.join(collar, p)
    return collar


def _climbing_cleats():
    """Staggered wooden climbing rungs & iron spike heads nailed up the -Y trunk face."""
    cleats = None
    spikes = None
    for idx, z_c in enumerate(range(380, 2650, 280)):
        x_off = -85 if (idx % 2 == 0) else 85
        plank = s3d.material(
            s3d.at(
                s3d.box("climbing_cleats" if cleats is None else "cleat", 480, 70, 95),
                x=x_off, y=-715, z=z_c,
            ),
            *CLEAT_MAT,
        )
        cleats = plank if cleats is None else s3d.join(cleats, plank)
        for sx in (-1, 1):
            nail = s3d.material(
                s3d.at(
                    s3d.box("spike_heads" if spikes is None else "spike", 28, 18, 28),
                    x=x_off + sx * 170, y=-761, z=z_c + 34,
                ),
                *IRON_MAT,
            )
            spikes = nail if spikes is None else s3d.join(spikes, nail)
    return cleats, spikes


def _bark_burls():
    """Old-growth bark burls and exposed heartwood lopped branch knots."""
    burls = s3d.material(
        s3d.at(s3d.box("bark_burls", 260, 180, 260), x=680, y=240, z=1250),
        *ROOT_MAT,
    )
    for p in (
        s3d.at(s3d.box("burl_w", 260, 200, 240), x=-690, y=-220, z=1620),
        s3d.at(s3d.box("burl_n", 220, 240, 280), x=-210, y=690, z=1120),
    ):
        burls = s3d.join(burls, s3d.material(p, *ROOT_MAT))

    knots = s3d.material(
        s3d.at(s3d.box("heart_knots", 50, 120, 150), x=838, y=240, z=1305),
        *HEART_MAT,
    )
    knots = s3d.join(
        knots,
        s3d.material(
            s3d.at(s3d.box("knot_w", 50, 130, 140), x=-848, y=-220, z=1670),
            *HEART_MAT,
        ),
    )
    return burls, knots


def build():
    cleats, spikes = _climbing_cleats()
    burls, knots = _bark_burls()
    return s3d.assembly(
        "tree_trunk_pillar_3x3",
        _trunk_core(),
        _root_buttresses(),
        _knee_braces(),
        _crown_collar(),
        cleats,
        spikes,
        burls,
        knots,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/tree_trunk_pillar_3x3.glb")
