"""Stylized low-poly tailgate ring-hook board with scoreboard pegs and suspended ring."""
import sand3d as s3d

WALNUT = ("walnut", "#5C3A22")
BRASS = ("brass", "#D8A84E")
ROPE = ("fabric", "#E8E2D0")
STEEL = ("steel", "#343A40")

WIDTH = 580
DEPTH = 460
HEIGHT = 1450


def build():
    s3d.facets(12)
    parts = []
    # Standing walnut post seated at z=0
    post_foot = s3d.at(s3d.material(s3d.box("post_foot", 220, 220, 40), *STEEL), x=0, y=120, z=0)
    post = s3d.at(s3d.material(s3d.box("walnut_post", 110, 110, 1320), *WALNUT), x=0, y=120, z=40)
    crossbar = s3d.at(s3d.material(s3d.box("scoreboard_crossbar", WIDTH, 48, 140), *WALNUT), x=0, y=120, z=1310)
    parts.extend([post_foot, post, crossbar])

    # Scoreboard pegs on crossbar
    for i, px in enumerate([-220, -160, 160, 220]):
        peg = s3d.at(s3d.material(s3d.box(f"score_peg_{i}", 24, 24, 60), *BRASS), x=px, y=96, z=1350)
        parts.append(peg)

    # Brass hook target on post
    hook_arm = s3d.at(s3d.material(s3d.box("brass_hook_arm", 120, 24, 24), *BRASS), x=0, y=50, z=1120)
    hook_tip = s3d.at(s3d.material(s3d.box("brass_hook_tip", 24, 24, 60), *BRASS), x=-50, y=50, z=1120)
    parts.extend([hook_arm, hook_tip])

    # Suspended string ring (torus at z=100..180)
    with s3d.facets(8):
        ring = s3d.at(s3d.material(s3d.torus("rope_ring", 180, 24), *ROPE), x=0, y=50, z=100)
        cord = s3d.at(s3d.material(s3d.cylinder("ring_cord", 16, 820), *ROPE), x=0, y=50, z=180)
        parts.extend([ring, cord])

    return s3d.assembly("ev_tailgate_games_ring_hook_board", *parts)
