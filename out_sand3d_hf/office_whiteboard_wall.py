"""Large wall-mounted dry-erase office whiteboard with marker tray."""
import sand3d as s3d

ALUMINIUM = ("aluminium", "#C4CCD2")
CERAMIC = ("ceramic", "#F6F8F8")
MARKER_COLORS = [
    ("black", "#1E2024"),
    ("red", "#D63228"),
    ("blue", "#2468B8"),
    ("green", "#288A4C"),
]
ERASER = ("foam", "#24272C")


def build():
    frame_top = s3d.at(
        s3d.material(s3d.box("board_frame_top", 1800, 36, 34), *ALUMINIUM),
        x=0,
        y=27,
        z=1166,
    )
    frame_bot = s3d.at(
        s3d.material(s3d.box("board_frame_bot", 1800, 36, 34), *ALUMINIUM),
        x=0,
        y=27,
        z=0,
    )
    frame_l = s3d.at(
        s3d.material(s3d.box("board_frame_left", 34, 36, 1132), *ALUMINIUM),
        x=-883,
        y=27,
        z=34,
    )
    frame_r = s3d.at(
        s3d.material(s3d.box("board_frame_right", 34, 36, 1132), *ALUMINIUM),
        x=883,
        y=27,
        z=34,
    )
    board = s3d.at(
        s3d.material(s3d.box("ceramic_writing_board", 1732, 24, 1132), *CERAMIC),
        x=0,
        y=27,
        z=34,
    )
    marker_tray = s3d.at(
        s3d.material(s3d.box("aluminium_marker_tray", 1792, 82, 22), *ALUMINIUM),
        x=0,
        y=-4,
        z=4,
    )
    eraser = s3d.at(
        s3d.material(s3d.box("felt_eraser_block", 120, 44, 32), *ERASER),
        x=240,
        y=-18,
        z=26,
    )
    parts = [frame_top, frame_bot, frame_l, frame_r, board, marker_tray, eraser]

    with s3d.facets(8):
        for idx, (cname, hexcol) in enumerate(MARKER_COLORS):
            marker = s3d.at(
                s3d.material(
                    s3d.cylinder(f"marker_{cname}", 18, 124),
                    "plastic",
                    color=hexcol,
                ),
                x=-320 + idx * 140,
                y=-18,
                z=22,
                ry=90,
            )
            parts.append(marker)

    return s3d.assembly("office_whiteboard_wall", *parts)
