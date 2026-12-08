"""Two carbon-face pickleball paddles, three wiffle balls, and a carry sleeve."""
import sand3d as s3d

CARBON = ("plastic", "#23262c")
CYAN = ("rubber", "#38e8ff")
PINK = ("rubber", "#ff5983")
LIME = ("plastic", "#d8ff38")
SLEEVE = ("fabric", "#2d323a")

PW, PH, PT = 190, 240, 18
HANDLE_W, HANDLE_H = 32, 120


def paddle(name, guard_mat, x, y, z):
    blade = s3d.at(s3d.material(s3d.box(name + "_blade", PW, PH, PT), *CARBON), x=x, y=y, z=z)
    handle = s3d.at(s3d.material(s3d.box(name + "_handle", HANDLE_W, HANDLE_H, PT), *CARBON), x=x, y=y - PH / 2 - HANDLE_H / 2 + 12, z=z)
    guard_l = s3d.at(s3d.material(s3d.box(name + "_guard_l", 12, PH - 20, PT + 4), *guard_mat), x=x - PW / 2 + 6, y=y, z=z - 2)
    guard_r = s3d.at(s3d.material(s3d.box(name + "_guard_r", 12, PH - 20, PT + 4), *guard_mat), x=x + PW / 2 - 6, y=y, z=z - 2)
    return [blade, handle, guard_l, guard_r]


def wiffle_ball(name, x, y, z):
    with s3d.facets(8):
        ball = s3d.at(s3d.material(s3d.sphere(name, 42), *LIME), x=x, y=y, z=z)
    return ball


def build():
    parts = []
    parts += paddle("paddle_cyan", CYAN, -105, 0, 0)
    parts += paddle("paddle_pink", PINK, 105, 0, 0)
    parts.append(wiffle_ball("wiffle_ball_1", -42, -180, 0))
    parts.append(wiffle_ball("wiffle_ball_2", 0, -180, 0))
    parts.append(wiffle_ball("wiffle_ball_3", 42, -180, 0))
    sleeve = s3d.at(s3d.material(s3d.box("carry_sleeve", 120, 120, 24), *SLEEVE), x=0, y=180, z=0)
    parts.append(sleeve)
    return s3d.assembly("hobby_paddle_tennis_pickleball_set", *parts)
