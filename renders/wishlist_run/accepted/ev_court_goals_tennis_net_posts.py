"""Stylized low-poly tennis net posts with brass winch crank and center strap."""
import sand3d as s3d

POST = ("painted_metal", "#1E5838")
BRASS = ("brass", "#D8A84E")
NET = ("fabric", "#202428")
STEEL = ("steel", "#343A40")

WIDTH = 2950
DEPTH = 420
HEIGHT = 1080


def build():
    parts = []
    # Twin square court posts seated at z=0
    for side, px in [("left", -1400), ("right", 1400)]:
        base_plate = s3d.at(
            s3d.material(s3d.box(f"post_base_{side}", 220, 220, 24), *STEEL),
            x=px,
            y=0,
            z=0,
        )
        post = s3d.at(
            s3d.material(s3d.box(f"court_post_{side}", 110, 110, HEIGHT), *POST),
            x=px,
            y=0,
            z=24,
        )
        cap = s3d.at(
            s3d.material(s3d.box(f"post_cap_{side}", 130, 130, 24), *BRASS),
            x=px,
            y=0,
            z=HEIGHT + 24,
        )
        parts.extend([base_plate, post, cap])

    # Center-strapped fabric net (top at z=1020)
    net_panel = s3d.at(
        s3d.material(s3d.box("tennis_net_fabric", 2690, 24, 820), *NET),
        x=0,
        y=0,
        z=200,
    )
    center_strap = s3d.at(
        s3d.material(s3d.box("center_court_strap", 44, 44, 840), *POST),
        x=0,
        y=0,
        z=24,
    )
    top_cord = s3d.at(
        s3d.material(s3d.box("net_top_white_cord", 2720, 36, 36), *STEEL),
        x=0,
        y=0,
        z=1020,
    )
    parts.extend([net_panel, center_strap, top_cord])

    # Brass hand-crank winch tensioner on right post
    with s3d.facets(8):
        winch_drum = s3d.at(
            s3d.material(s3d.cylinder("winch_drum", 64, 120), *BRASS),
            x=1400,
            y=-55,
            z=320,
            rx=90,
        )
        winch_arm = s3d.at(
            s3d.material(s3d.box("winch_crank_arm", 24, 24, 140), *BRASS),
            x=1400,
            y=-165,
            z=260,
        )
        winch_grip = s3d.at(
            s3d.material(s3d.cylinder("winch_crank_grip", 32, 90), *STEEL),
            x=1400,
            y=-165,
            z=260,
            rx=90,
        )
        parts.extend([winch_drum, winch_arm, winch_grip])

    return s3d.assembly("ev_court_goals_tennis_net_posts", *parts)
