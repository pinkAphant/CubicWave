"""Stylized low-poly A-frame carnival sideshow banner easel with painted canvas."""
import sand3d as s3d

OAK = ("oak", "#865A34")
CANVAS = ("fabric", "#E8DCC2")
RED = ("painted_metal", "#B82E2E")
ROPE = ("fabric", "#C8A878")

WIDTH = 1350
DEPTH = 780
HEIGHT = 2250


def build():
    parts = []
    # Twin A-frame oak uprights (front & back)
    for side, sx in [("left", -1), ("right", 1)]:
        for face, sy in [("front", -1), ("back", 1)]:
            leg = s3d.at(
                s3d.material(s3d.box(f"oak_upright_{side}_{face}", 72, 72, HEIGHT), *OAK),
                x=sx * (WIDTH // 2 - 36),
                y=sy * (DEPTH // 2 - 36),
                z=0,
            )
            parts.append(leg)

    # Cross tie beams connecting front and back uprights
    for beam_name, bz in [("tie_beam_low", 220), ("tie_beam_mid", 1120), ("tie_beam_top", HEIGHT - 72)]:
        beam = s3d.at(
            s3d.material(s3d.box(beam_name, WIDTH - 144, 72, 72), *OAK),
            x=0,
            y=DEPTH // 2 - 36,
            z=bz,
        )
        parts.append(beam)

    # Painted canvas sideshow banner panel
    banner = s3d.at(
        s3d.material(s3d.box("sideshow_canvas_banner", WIDTH - 220, 24, 1180), *CANVAS),
        x=0,
        y=-120,
        z=320,
    )
    banner_stripe = s3d.at(
        s3d.material(s3d.box("banner_red_heraldry", WIDTH - 320, 12, 220), *RED),
        x=0,
        y=-132,
        z=820,
    )
    parts.extend([banner, banner_stripe])

    # Rope lashings at corners
    for sx in (-1, 1):
        for bz in (220, 1120):
            rope = s3d.at(
                s3d.material(s3d.box(f"rope_lashing_{sx}_{bz}", 48, 48, 48), *ROPE),
                x=sx * (WIDTH // 2 - 36),
                y=-120,
                z=bz,
            )
            parts.append(rope)

    return s3d.assembly("ev_circus_tent_rig_sideshow_banner_easel", *parts)
