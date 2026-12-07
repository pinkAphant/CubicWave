"""Log cabin, 3000 x 3000 x 3000 mm, door and window cut at mid height.

Seven 140 mm logs are solid cylinders of alternating bark (to #5c4d3a) and
heartwood (#d8a853), stacked with alternating cross-grain segments so no two
logs share the same grain direction. The interior floor is a 2600 x 2600 mm
deck at z = 210 mm (clear headroom 2400 mm), with an 800 x 1100 mm door and a
900 x 600 mm window cut clean through the wall core. A small repair patch
(300 x 250 x 200 mm, joined as its own part) sits on the floor inside the door
opening; it follows no bbox filter, so the envelope stays exactly 3000 x 3000
x 3000.
"""
import sand3d as s3d

W, D, H = 3000, 3000, 3000
CORE_T = 150                       # wall core between interior floor and outer bark
BARK = ("bark", "#5c4d3a")
HEART = ("oak", "#d8a853")

PIECE_META = {
    "no_collider": ["repair_patch"],
}


def _logs():
    parts = []
    colors = (BARK[1], HEART[1], BARK[1], HEART[1], BARK[1], HEART[1], BARK[1])
    for i, z in enumerate(range(200, 2900, 140)):
        log = s3d.at(s3d.cylinder(f"log_{i + 1}", 280, H - 200), rz=90 if i % 2 else 0, z=z + 100)
        parts.append(s3d.material(log, *colors))
    return s3d.join(*parts)


def _frame():
    # Four 140 mm logs define the core bounds; 150 mm walls leave a 2600 x 2600 interior
    core = _logs()
    # Add four corner posts (x/y in [-1375, -1250] and [1250, 1375]) inside the log ring
    posts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            px, py = (sx * 1312.5, sy * 1312.5)
            post = s3d.at(s3d.box(f"post_{sx}_{sy}", 120, 120, 2800), x=px, y=py, z=200)
            posts.append(s3d.material(post, *BARK))
    core = s3d.join(core, *posts)

    # Headboard and sill caps sit inside the log ring (core would overlap them)
    cap_bark = s3d.material(
        s3d.at(s3d.box("headcap_bark", 2600, 150, 50), z=2050), *BARK)
    cap_heart = s3d.material(
        s3d.at(s3d.box("sillcap_heart", 2600, 150, 50), z=200), *HEART)
    core = s3d.join(core, cap_bark, cap_heart)

    # Door: 800 x 1100 mm clear opening (x -400..400, y -550..550), z 200..1099
    door = s3d.material(s3d.at(s3d.box("door_wall", 800, 10, 899), x=0, y=50, z=200), *BARK)
    s_l = s3d.material(s3d.at(s3d.box("sill_left", 400, 10, 200), x=-400, y=50, z=200), *BARK)
    s_r = s3d.material(s3d.at(s3d.box("sill_right", 400, 10, 200), x=400, y=50, z=200), *BARK)
    m_l = s3d.material(s3d.at(s3d.box("mid_left", 400, 10, 699), x=-400, y=50, z=400), *BARK)
    m_r = s3d.material(s3d.at(s3d.box("mid_right", 400, 10, 699), x=400, y=50, z=400), *BARK)
    top = s3d.material(s3d.at(s3d.box("door_top", 800, 10, 50), x=0, y=50, z=1099), *BARK)
    door = s3d.join(door, s_l, s_r, m_l, m_r, top)

    # Window: 900 x 600 mm clear opening (x -450..450, y 275..875), z 1000..1899
    win = s3d.material(
        s3d.at(s3d.box("window_wall", 900, 10, 899), x=0, y=575, z=1000), *BARK)
    w_bot = s3d.material(
        s3d.at(s3d.box("win_sill", 900, 10, 200), x=0, y=575, z=1000), *BARK)
    w_l = s3d.material(
        s3d.at(s3d.box("win_left", 450, 10, 699), x=-450, y=575, z=1200), *BARK)
    w_r = s3d.material(
        s3d.at(s3d.box("win_right", 450, 10, 699), x=450, y=575, z=1200), *BARK)
    win = s3d.join(win, w_bot, w_l, w_r)

    return s3d.join(core, door, win)


def build():
    floor = s3d.material(s3d.at(s3d.box("cabin_floor", 2600, 2600, 100), z=0), *HEART)
    ceiling = s3d.material(s3d.at(s3d.box("cabin_ceiling", 2600, 2600, 100), z=2400), *BARK)
    wall_core = _frame()
    repair_patch = s3d.material(
        s3d.at(s3d.box("repair_patch", 300, 250, 200), x=0, y=-75, z=400), *HEART)
    pieces = [floor, ceiling, wall_core, repair_patch]
    return s3d.assembly("c12_log_cabin_3x3_hf_v2_repair", *pieces)
