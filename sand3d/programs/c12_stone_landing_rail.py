"""Straight 3 m landing guardrail, flush in height with the stair handrails."""
import sand3d as s3d

TOP_RAIL_ABOVE_WALKING_MM = 1000
METAL = ("steel", "#66747A")


def build():
    parts = []
    top = s3d.at(s3d.box("landing_rail_top", 3000, 60, 60), z=1000)
    mid = s3d.at(s3d.box("landing_rail_mid", 3000, 50, 50), z=500)
    parts.extend((top, mid))
    for index, x in enumerate((-1470, 0, 1470)):
        parts.append(s3d.at(s3d.box(f"landing_rail_post_{index}", 60, 60, 1000), x=x))
    for part in parts:
        s3d.material(part, *METAL)
    return s3d.assembly("c12_stone_landing_rail", *parts)


if __name__ == "__main__":
    s3d.export(build(), "delivery/beach-stairs/c12_stone_landing_rail.glb")
