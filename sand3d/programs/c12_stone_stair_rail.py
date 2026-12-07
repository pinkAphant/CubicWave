"""Continuous paired metal handrails for c12_stone_stair_3x6.

The rail centre planes sit outside the 3 m walking width.  Sloped members use
trimesh colliders so their large world-axis bounds cannot obstruct the treads.
"""
import sand3d as s3d

INNER_FACE_X_MM = 1520
RAIL_CENTER_X_MM = 1560
RAIL_WIDTH_MM = 80
METAL = ("steel", "#66747A")


def height_at(y_mm):
    """Lower rail face: 1000 mm above the exact stair pitch line."""
    return 1000 + (y_mm + 3000) / 2


def _sloped_rail(name, x_center):
    profile = [(height_at(-3000), -3000), (height_at(3000), 3000),
               (height_at(3000) + 60, 3000), (height_at(-3000) + 60, -3000)]
    rail = s3d.at(s3d.extrude(name, s3d.poly(profile), RAIL_WIDTH_MM),
                  ry=-90, x=x_center + RAIL_WIDTH_MM / 2)
    s3d.material(rail, *METAL)
    return rail


def build():
    parts = []
    for side, x in (("left", -RAIL_CENTER_X_MM), ("right", RAIL_CENTER_X_MM)):
        parts.append(_sloped_rail(f"stair_rail_{side}", x))
        for index, y in enumerate((-3000, -1500, 0, 1500, 3000)):
            base = (y + 3000) / 2
            post = s3d.at(s3d.box(f"stair_rail_{side}_post_{index}", 80, 80, 1000),
                          x=x, y=y, z=base)
            s3d.material(post, *METAL)
            parts.append(post)
    return s3d.assembly("c12_stone_stair_rail", *parts)


PIECE_META = {"colliderMode": "trimesh", "root_extras": {"clearWalkingWidthMm": 3000}}


if __name__ == "__main__":
    s3d.export(build(), "delivery/beach-stairs/c12_stone_stair_rail.glb")
