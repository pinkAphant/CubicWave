"""Wall-mounted industrial steel electrical circuit-breaker subpanel (520x180x880mm)."""
import sand3d as s3d

GREY = ("painted_metal", "#767E86")
DARK = ("plastic", "#1E2024")
WHITE = ("plastic", "#F2F4F0")
CHROME = ("chrome", "#D4DCE2")
YELLOW = ("painted_metal", "#E8BC1E")


def build():
    # Hollowed NEMA box (520x156x760 at y=+12, z=0) built from walls
    cy = 12
    wall_l = s3d.at(s3d.material(s3d.box("nema_wall_l", 44, 156, 760), *GREY), x=-238, y=cy, z=0)
    wall_r = s3d.at(s3d.material(s3d.box("nema_wall_r", 44, 156, 760), *GREY), x=238, y=cy, z=0)
    wall_b = s3d.at(s3d.material(s3d.box("nema_wall_b", 432, 156, 44), *GREY), x=0, y=cy, z=0)
    wall_t = s3d.at(s3d.material(s3d.box("nema_wall_t", 432, 156, 44), *GREY), x=0, y=cy, z=716)
    wall_back = s3d.at(s3d.material(s3d.box("nema_back", 432, 44, 672), *GREY), x=0, y=cy + 56, z=44)

    # Twin top steel conduit pipes (z=760..880)
    with s3d.facets(10):
        pipe_l = s3d.at(s3d.material(s3d.cylinder("conduit_pipe_l", 38, 120), *GREY), x=-120, y=cy, z=760)
        pipe_r = s3d.at(s3d.material(s3d.cylinder("conduit_pipe_r", 38, 120), *GREY), x=120, y=cy, z=760)

    parts = [wall_l, wall_r, wall_b, wall_t, wall_back, pipe_l, pipe_r]

    # Dual-column bank of 16 dark plastic toggle breaker switches + directory card
    for col, bx in [("l", -85), ("r", 45)]:
        for row in range(8):
            bz = 140 + row * 62
            sw = s3d.at(s3d.material(s3d.box(f"breaker_{col}_{row}", 46, 26, 22), *DARK), x=bx, y=cy + 22, z=bz)
            parts.append(sw)

    dir_card = s3d.at(s3d.material(s3d.box("circuit_directory_card", 90, 12, 240), *WHITE), x=145, y=cy + 30, z=260)
    parts.append(dir_card)

    # Hinged flush steel cover door with chrome turn-latch and yellow hazard plaque
    door_panel = s3d.at(s3d.material(s3d.box("panel_cover_door", 500, 20, 740), *GREY), x=0, y=cy - 76, z=10)
    latch = s3d.at(s3d.material(s3d.box("chrome_turn_latch", 28, 16, 48), *CHROME), x=190, y=cy - 94, z=360)
    hazard = s3d.at(s3d.material(s3d.box("hazard_plaque", 96, 12, 96), *YELLOW), x=0, y=cy - 88, z=460)
    door_grp = s3d.group("panel_door_group", door_panel, latch, hazard)
    s3d.joint(
        "panel_door_hinge",
        door_grp,
        on=s3d.bbox(wall_l, "-X-Y-Z"),
        kind="revolute",
        axis="-Z",
        range=(0, 120),
    )

    return s3d.assembly("ind_wall_breaker_panel", *parts, door_grp)
