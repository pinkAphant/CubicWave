"""fire_escape_roof_ladder_3m: 720x620x3500 vertical gooseneck roof-access fire-escape ladder.

Twin 40 mm dark steel side rails with wall standoff brackets rising to z=3000, ten
32 mm cylindrical rungs spaced 300 mm apart, and twin curved gooseneck parapet
return rails cresting z=3500.
"""
import sand3d as s3d

STEEL = ("steel", "#2f343b")

RAIL_X = 340
RAIL_Y = -270


def build():
    parts = []

    # Twin side rails and wall standoff brackets.
    for i, rx in enumerate((-RAIL_X, RAIL_X)):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"side_rail_{i}", 40, 40, 3000), x=rx, y=RAIL_Y, z=0), *STEEL))
    for j, bz in enumerate((300, 1500, 2700)):
        for i, rx in enumerate((-RAIL_X, RAIL_X)):
            parts.append(s3d.material(
                s3d.at(s3d.box(f"standoff_{j}_{i}", 36, 600, 40), x=rx, y=30, z=bz), *STEEL))

    # Ten cylindrical rungs spaced 300 mm apart.
    with s3d.facets(8):
        for k in range(10):
            parts.append(s3d.material(
                s3d.at(s3d.cylinder(f"rung_{k:02d}", 32, 680), x=-340, y=RAIL_Y,
                       z=150 + 300 * k, ry=90), *STEEL))

    # Twin gooseneck parapet return rails (box-segment necks) cresting z=3500.
    for i, rx in enumerate((-RAIL_X, RAIL_X)):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"gooseneck_rise_{i}", 32, 32, 480), x=rx, y=RAIL_Y, z=2940), *STEEL))
        parts.append(s3d.material(
            s3d.at(s3d.box(f"gooseneck_elbow_{i}", 32, 228, 40), x=rx + 6, y=-160, z=3411, rx=15.24),
            *STEEL))
        parts.append(s3d.material(
            s3d.at(s3d.box(f"gooseneck_crest_{i}", 40, 320, 40), x=rx, y=90, z=3460), *STEEL))
        parts.append(s3d.material(
            s3d.at(s3d.box(f"gooseneck_drop_{i}", 32, 40, 176), x=rx, y=225, z=3320), *STEEL))

    return s3d.assembly("fire_escape_roof_ladder_3m", *parts)
