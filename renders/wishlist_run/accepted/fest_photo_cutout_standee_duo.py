"""Twin face-hole carnival strongman & mermaid standee on braced oak board."""
import sand3d as s3d

OAK = ("oak", "#C8A97E")
RED = ("painted_metal", "#DC2626")
CYAN = ("painted_metal", "#38BDF8")
YELLOW = ("painted_metal", "#FACC15")

WIDTH = 1280
DEPTH = 460
HEIGHT = 1780


def build():
    parts = []
    # Twin braced oak base feet at z=0
    for side, sx in [("left", -480), ("right", 480)]:
        foot = s3d.at(
            s3d.material(s3d.box(f"standee_foot_{side}", 120, DEPTH, 48), *OAK),
            x=sx,
            z=0,
        )
        parts.append(foot)

    # Main plywood backing board (1280 x 40 x 1620 at z=48)
    board = s3d.at(
        s3d.material(s3d.box("standee_backing_board", WIDTH, 40, HEIGHT - 48), *OAK),
        y=10,
        z=48,
    )
    # Two oval face cutouts (180 x 220 mm)
    with s3d.facets(8):
        cut_l = s3d.at(
            s3d.extrude("face_cut_l", s3d.ellipse(180, 220), 80),
            x=-280,
            y=40,
            z=1380,
            rx=90,
        )
        cut_r = s3d.at(
            s3d.extrude("face_cut_r", s3d.ellipse(180, 220), 80),
            x=280,
            y=40,
            z=1380,
            rx=90,
        )
    board = s3d.cut(board, cut_l, cut_r)
    parts.append(board)

    # Vibrant painted_metal carnival silhouettes mounted on front (y=-10)
    # Left: Strongman (red torso, yellow trunks, cyan head)
    strongman_torso = s3d.at(
        s3d.material(s3d.box("strongman_torso", 360, 24, 480), *RED),
        x=-280,
        y=-18,
        z=820,
    )
    strongman_head = s3d.at(
        s3d.material(s3d.box("strongman_head", 200, 24, 220), *CYAN),
        x=-280,
        y=-18,
        z=1300,
    )
    strongman_trunks = s3d.at(
        s3d.material(s3d.box("strongman_trunks", 280, 24, 220), *YELLOW),
        x=-280,
        y=-18,
        z=600,
    )
    # Right: Mermaid (cyan torso, yellow tail, red head)
    mermaid_torso = s3d.at(
        s3d.material(s3d.box("mermaid_torso", 320, 24, 440), *CYAN),
        x=280,
        y=-18,
        z=860,
    )
    mermaid_head = s3d.at(
        s3d.material(s3d.box("mermaid_head", 200, 24, 220), *RED),
        x=280,
        y=-18,
        z=1300,
    )
    mermaid_tail = s3d.at(
        s3d.material(s3d.box("mermaid_tail", 260, 24, 320), *YELLOW),
        x=280,
        y=-18,
        z=540,
    )
    parts.extend([strongman_torso, strongman_head, strongman_trunks, mermaid_torso, mermaid_head, mermaid_tail])

    return s3d.assembly("fest_photo_cutout_standee_duo", *parts)
