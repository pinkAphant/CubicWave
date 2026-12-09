"""Stainless single-tier bar speed rail holding five colorful well liquor bottles."""
import sand3d as s3d

STEEL = ("brushed_steel", "#788088")
GLASS = ("glass", "#38a8b8")
CAP = ("plastic", "#22262C")

BOTTLE_SPECS = [
    (-220, ("glass", "#38a8b8"), ("plastic", "#22262C")),
    (-110, ("glass", "#b83838"), ("plastic", "#22262C")),
    (0, ("glass", "#38b868"), ("plastic", "#22262C")),
    (110, ("glass", "#b88838"), ("plastic", "#22262C")),
    (220, ("glass", "#8838b8"), ("plastic", "#22262C")),
]


def build():
    parts = []
    # Stainless speed rail seated at z=0 (620 x 128 x 168)
    rail_base = s3d.at(
        s3d.material(s3d.box("speed_rail_base", 620, 128, 16), *STEEL),
        z=0,
    )
    rail_back = s3d.at(
        s3d.material(s3d.box("speed_rail_back", 620, 16, 152), *STEEL),
        y=56,
        z=16,
    )
    parts.extend([rail_base, rail_back])

    with s3d.facets(8):
        for idx, (bx, g_mat, c_mat) in enumerate(BOTTLE_SPECS, 1):
            bottle = s3d.at(
                s3d.material(s3d.cylinder(f"well_bottle_{idx}", 64, 124), *g_mat),
                x=bx,
                y=-8,
                z=16,
            )
            cap = s3d.at(
                s3d.material(s3d.cylinder(f"well_bottle_cap_{idx}", 32, 28), *c_mat),
                x=bx,
                y=-8,
                z=140,
            )
            parts.extend([bottle, cap])

    return s3d.assembly("bar_speed_rail_rack", *parts)
