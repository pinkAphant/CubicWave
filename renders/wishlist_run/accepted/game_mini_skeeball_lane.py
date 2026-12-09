"""Tabletop pine mini skee-roll lane seated at z=0 with painted metal target rings and ball return gutter."""
import sand3d as s3d

PINE = ("pine", "#B48854")
RED = ("painted_metal", "#C43228")
CREAM = ("painted_metal", "#F2E9D4")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    parts = []
    # Main lane deck (380 x 980 x 44 at z=0)
    deck = s3d.at(s3d.material(s3d.box("skeeball_lane_deck", 380, 980, 44), *PINE), z=0)
    parts.append(deck)

    # Left & right raised side rails (z=44..96)
    for side, sx in [("left", -170), ("right", 170)]:
        rail = s3d.at(s3d.material(s3d.box(f"skeeball_rail_{side}", 40, 980, 52), *PINE), x=sx, z=44)
        parts.append(rail)

    # Painted metal target rings & bullseye at far end (y=+340)
    with s3d.facets(8):
        for i, (td, tx) in enumerate([(110, -90), (110, 90)]):
            ring = s3d.at(s3d.material(s3d.torus(f"skeeball_target_ring_{i}", td, 24), *RED), x=tx, y=340, z=44)
            parts.append(ring)
        bullseye = s3d.at(s3d.material(s3d.cylinder("skeeball_bullseye", 70, 24), *CREAM), x=0, y=340, z=44)
        parts.append(bullseye)

    # Brushed steel ball-return gutter along right rail
    gutter = s3d.at(s3d.material(s3d.box("skeeball_ball_gutter", 36, 920, 24), *STEEL), x=170, y=0, z=96)
    parts.append(gutter)

    return s3d.assembly("game_mini_skeeball_lane", *parts)
