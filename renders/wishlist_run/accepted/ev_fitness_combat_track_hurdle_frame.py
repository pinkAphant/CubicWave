"""L-base counterweighted athletics hurdle with striped top gate bar."""
import sand3d as s3d

ALU = ("aluminium", "#C8D0D8")
WHITE = ("plastic", "#F2F4F6")
RED = ("plastic", "#D6342C")
RUBBER = ("rubber", "#22262C")

WIDTH = 1220
DEPTH = 720
HEIGHT = 1060


def build():
    parts = []
    # L-base counterweighted feet seated at z=0
    for side, sx in [("left", -1), ("right", 1)]:
        foot = s3d.at(
            s3d.material(s3d.box(f"hurdle_foot_{side}", 120, DEPTH, 48), *RUBBER),
            x=sx * (WIDTH // 2 - 60),
            z=0,
        )
        upright = s3d.at(
            s3d.material(s3d.box(f"hurdle_upright_{side}", 48, 48, HEIGHT - 48), *ALU),
            x=sx * (WIDTH // 2 - 60),
            z=48,
        )
        parts.extend([foot, upright])

    # Striped top gate bar (1060 mm tall)
    top_bar = s3d.at(
        s3d.material(s3d.box("hurdle_top_bar", WIDTH, 44, 120), *WHITE),
        z=HEIGHT - 120,
    )
    stripe_l = s3d.at(
        s3d.material(s3d.box("hurdle_stripe_l", 180, 48, 120), *RED),
        x=-WIDTH // 2 + 180,
        z=HEIGHT - 120,
    )
    stripe_r = s3d.at(
        s3d.material(s3d.box("hurdle_stripe_r", 180, 48, 120), *RED),
        x=WIDTH // 2 - 180,
        z=HEIGHT - 120,
    )
    parts.extend([top_bar, stripe_l, stripe_r])

    # Lower crossbar brace
    brace = s3d.at(
        s3d.material(s3d.box("hurdle_lower_brace", WIDTH - 168, 32, 36), *ALU),
        z=320,
    )
    parts.append(brace)

    return s3d.assembly("ev_fitness_combat_track_hurdle_frame", *parts)
