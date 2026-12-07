"""smash_barricade_crowd_steel: smashable galvanized steel interlocking crowd-control barricade at z=0 (2240x520x1120mm).

Two wide splayed steel bridge feet (400x520x160 at x=+-920), a rounded tubular steel outer perimeter hoop (facets(8), d=42, z=160..1120), 14 vertical steel infill picket tubes (d=20), and left/right side interlocking hook-and-eye lug plates.
"""
import sand3d as s3d

STEEL = ("steel", "#9AA3AB")
BRUSHED = ("brushed_steel", "#7E8790")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "smash_barricade_crowd_steel",
    "mass_kg": {"smash_barricade_crowd_steel": 19.0},
    "root_extras": {"propRole": "smashable_barricade", "socketType": "prop", "contactDots": []},
}

HOOP_X = 1099
INFILL_N = 14
INFILL_X0 = -1001
INFILL_PITCH = 154


def build():
    parts = []
    for side, fx in (("l", -920), ("r", 920)):
        foot = s3d.material(s3d.box(f"bridge_foot_{side}", 400, 520, 160), *BRUSHED)
        s3d.at(foot, x=fx, z=0)
        parts.append(foot)

    with s3d.facets(8):
        for side, vx in (("l", -HOOP_X), ("r", HOOP_X)):
            upright = s3d.material(s3d.cylinder(f"hoop_upright_{side}", 42, 960), *STEEL)
            s3d.at(upright, x=vx, z=160)
            parts.append(upright)
        rail_low = s3d.material(s3d.cylinder("hoop_rail_low", 42, 2198), *STEEL)
        s3d.at(rail_low, ry=90, x=-HOOP_X, z=181)
        parts.append(rail_low)
        rail_top = s3d.material(s3d.cylinder("hoop_rail_top", 42, 2198), *STEEL)
        s3d.at(rail_top, ry=90, x=-HOOP_X, z=1099)
        parts.append(rail_top)

        for i in range(INFILL_N):
            picket = s3d.material(s3d.cylinder(f"infill_picket_{i:02d}", 20, 876), *STEEL)
            s3d.at(picket, x=INFILL_X0 + INFILL_PITCH * i, z=202)
            parts.append(picket)

    for side, lx in (("l", -1112), ("r", 1112)):
        for tag, z0 in (("low", 620), ("high", 820)):
            lug = s3d.material(s3d.box(f"lug_{side}_{tag}", 16, 70, 90), *BRUSHED)
            s3d.at(lug, x=lx, z=z0)
            parts.append(lug)

    return s3d.assembly("smash_barricade_crowd_steel", *parts)
