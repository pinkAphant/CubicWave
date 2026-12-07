"""Wall-mounted garage steel mechanic pegboard loaded with hand tools and tilt bins."""
import sand3d as s3d

DARK_GREY = ("painted_metal", "#363B42")
CHROME = ("chrome", "#D4DCE2")
RED = ("plastic", "#C82E28")
BLUE = ("plastic", "#2255A4")
BIRCH = ("birch", "#D5B17E")
STEEL = ("steel", "#4A5058")

WIDTH = 1220
DEPTH = 120
HEIGHT = 880


def build():
    parts = []
    # Framed pegboard backing (24 mm thick) at y=+36..+60 (rear of 120 mm depth)
    board = s3d.at(
        s3d.material(s3d.box("pegboard_panel", WIDTH, 24, HEIGHT), *DARK_GREY),
        y=48,
        z=0,
    )
    parts.append(board)

    # Row of 5 chunky chrome box-end wrenches (top-left)
    for i in range(5):
        wx = -500 + i * 74
        wlen = 220 - i * 24
        wz = 560 + i * 12
        wrench = s3d.at(
            s3d.material(s3d.box(f"peg_wrench_{i + 1}", 24, 14, wlen), *CHROME),
            x=wx,
            y=30,
            z=wz,
        )
        parts.append(wrench)

    # 4 red-and-blue handled screwdrivers (top-center)
    for i in range(4):
        sx = -80 + i * 64
        mat = RED if i % 2 == 0 else BLUE
        handle = s3d.at(
            s3d.material(s3d.box(f"peg_screwdriver_handle_{i + 1}", 26, 26, 100), *mat),
            x=sx,
            y=24,
            z=680,
        )
        blade = s3d.at(
            s3d.material(s3d.box(f"peg_screwdriver_blade_{i + 1}", 10, 10, 120), *CHROME),
            x=sx,
            y=32,
            z=560,
        )
        parts.extend([handle, blade])

    # Birch-handled claw hammer (top-right)
    hammer_handle = s3d.at(
        s3d.material(s3d.box("peg_hammer_handle", 28, 22, 260), *BIRCH),
        x=260,
        y=26,
        z=480,
    )
    hammer_head = s3d.at(
        s3d.material(s3d.box("peg_hammer_head", 110, 32, 36), *STEEL),
        x=260,
        y=22,
        z=730,
    )
    parts.extend([hammer_handle, hammer_head])

    # Pliers & hacksaw silhouette (right)
    pliers = s3d.at(
        s3d.material(s3d.box("peg_pliers", 36, 16, 190), *RED),
        x=380,
        y=30,
        z=540,
    )
    saw_frame = s3d.at(
        s3d.material(s3d.box("peg_hacksaw_frame", 24, 18, 340), *BLUE),
        x=490,
        y=28,
        z=440,
    )
    saw_blade = s3d.at(
        s3d.material(s3d.box("peg_hacksaw_blade", 16, 10, 300), *CHROME),
        x=520,
        y=32,
        z=460,
    )
    parts.extend([pliers, saw_frame, saw_blade])

    # Bottom row of 4 red plastic small-parts tilt bins (reaching y=-60 -> total depth 120 mm)
    for i in range(4):
        bx = -420 + i * 280
        bin_outer = s3d.at(
            s3d.material(s3d.box(f"peg_parts_bin_{i + 1}", 240, 96, 150), *RED),
            x=bx,
            y=-12,
            z=40,
        )
        bin_cav = s3d.at(
            s3d.box(f"peg_bin_cav_{i + 1}", 216, 72, 126),
            x=bx,
            y=-12,
            z=64,
        )
        parts.append(s3d.cut(bin_outer, bin_cav))

    return s3d.assembly("garage_pegboard_tool_wall", *parts)
