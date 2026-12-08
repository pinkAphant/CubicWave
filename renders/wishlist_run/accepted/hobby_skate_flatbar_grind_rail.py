"""Adjustable square-tube steel skate grind rail with telescoping legs."""
import sand3d as s3d

RAIL_RED = ("painted_metal", "#D42626")
STEEL = ("steel", "#23262C")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    # Wide rubber floor feet at z=0..24
    for side, fx in [("left", -760), ("right", 760)]:
        foot = s3d.at(
            s3d.material(s3d.box(f"floor_foot_{side}", 140, 420, 24), *RUBBER),
            x=fx,
            z=0,
        )
        parts.append(foot)

    # Dual telescoping steel legs (z=24..270)
    for side, fx in [("left", -760), ("right", 760)]:
        leg = s3d.at(
            s3d.material(s3d.box(f"rail_leg_{side}", 50, 50, 246), *STEEL),
            x=fx,
            z=24,
        )
        parts.append(leg)

    # 50 mm square red rail spanning 1800 mm at z=270..320
    rail = s3d.at(
        s3d.material(s3d.box("grind_rail_bar", 1800, 50, 50), *RAIL_RED),
        z=270,
    )
    parts.append(rail)

    return s3d.assembly("hobby_skate_flatbar_grind_rail", *parts)
