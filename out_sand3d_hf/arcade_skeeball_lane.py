"""Classic arcade skee-ball alley rolling lane with target headbox and marquee."""
import sand3d as s3d

OAK = ("oak", "#B8844A")
CRIMSON = ("painted_metal", "#B82828")
YELLOW = ("light", "#FFD43B")

WIDTH = 820
DEPTH = 2900
HEIGHT = 2060


def build():
    parts = []
    # Main lane base (z=0..460, y=-1450..+1450)
    lane_base = s3d.at(
        s3d.material(s3d.box("skeeball_lane_base", WIDTH, DEPTH, 460), *CRIMSON),
        z=0,
    )
    # Oak bowling lane deck (z=460..484) + side bumper rails
    lane_deck = s3d.at(
        s3d.material(s3d.box("skeeball_oak_deck", 640, 2100, 24), *OAK),
        x=-40,
        y=-400,
        z=460,
    )
    rail_l = s3d.at(s3d.material(s3d.box("skeeball_rail_left", 50, 2100, 90), *CRIMSON), x=-385, y=-400, z=460)
    rail_r = s3d.at(s3d.material(s3d.box("skeeball_rail_right", 50, 2100, 90), *CRIMSON), x=385, y=-400, z=460)
    # Curved jump-ramp lip at far end of lane
    ramp = s3d.at(s3d.material(s3d.wedge("skeeball_jump_ramp", 640, 320, 110), *OAK), x=-40, y=500, z=484)
    parts.extend([lane_base, lane_deck, rail_l, rail_r, ramp])

    # Right-side ball return gutter with 5 oak balls
    gutter = s3d.at(s3d.material(s3d.box("skeeball_return_gutter", 70, 2000, 36), *CRIMSON), x=320, y=-420, z=460)
    parts.append(gutter)
    with s3d.facets(8):
        for i in range(5):
            ball = s3d.at(
                s3d.material(s3d.sphere(f"skeeball_oak_ball_{i + 1}", 64), *OAK),
                x=320,
                y=-1200 + i * 90,
                z=492,
            )
            parts.append(ball)

    # Tall target headbox (z=460..1760, y=+650..+1450)
    headbox = s3d.at(
        s3d.material(s3d.box("skeeball_target_headbox", WIDTH, 800, 1300), *CRIMSON),
        y=1050,
        z=460,
    )
    target_board = s3d.at(
        s3d.material(s3d.box("skeeball_target_board", 740, 36, 960), *OAK),
        y=638,
        z=680,
    )
    parts.extend([headbox, target_board])

    # 5 concentric circular scoring rings (facets(12), stepped in Y inside target_board y=620..656)
    with s3d.facets(12):
        for idx, (rz, rd, ry) in enumerate([(840, 520, 632), (880, 360, 628), (920, 220, 624), (1180, 140, 632), (1380, 120, 632)], start=1):
            ring = s3d.at(
                s3d.material(s3d.tube(f"skeeball_ring_{idx}", rd, rd - 40, 22), *CRIMSON),
                y=ry,
                z=rz,
                rx=90,
            )
            parts.append(ring)

    # Illuminated yellow-and-red score marquee hood rising to z=2060
    marquee_hood = s3d.at(
        s3d.material(s3d.box("skeeball_marquee_hood", WIDTH, 500, 300), *CRIMSON),
        y=1200,
        z=1760,
    )
    marquee_face = s3d.at(
        s3d.material(s3d.box("skeeball_score_marquee", 720, 20, 220), *YELLOW),
        y=944,
        z=1800,
    )
    parts.extend([marquee_hood, marquee_face])

    return s3d.assembly("arcade_skeeball_lane", *parts)
