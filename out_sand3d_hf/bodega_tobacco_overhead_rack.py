"""Wall-mounted bodega tobacco and carton pusher rack with twin hinged frosted-glass doors."""
import sand3d as s3d

CABINET_BLACK = ("painted_metal", "#24262A")
GLASS = ("glass", "#DCE6EC")
CHROME = ("chrome", "#D2D8E0")
PACK_COLS = (
    ("plastic", "#D93829"),
    ("plastic", "#2E86AB"),
    ("plastic", "#2E7D32"),
    ("plastic", "#D4A017"),
    ("plastic", "#ECEAE0"),
)

W, D, H = 1200, 320, 1100


def build():
    parts = []
    # Matte-black wall cabinet outer shell (open front -Y) built from back, left, right, top, bottom
    back = s3d.at(s3d.material(s3d.box("cabinet_back_wall", 1188, 28, 1088), *CABINET_BLACK), x=0, y=138, z=6)
    bot = s3d.at(s3d.material(s3d.box("cabinet_bottom_plate", 1192, 290, 28), *CABINET_BLACK), x=0, y=-10, z=0)
    top = s3d.at(s3d.material(s3d.box("cabinet_top_plate", 1192, 290, 28), *CABINET_BLACK), x=0, y=-10, z=1072)
    left_w = s3d.at(s3d.material(s3d.box("cabinet_left_wall", 28, 290, 1048), *CABINET_BLACK), x=-586, y=-10, z=26)
    right_w = s3d.at(s3d.material(s3d.box("cabinet_right_wall", 28, 290, 1048), *CABINET_BLACK), x=586, y=-10, z=26)
    parts.extend([back, bot, top, left_w, right_w])

    # 5 shallow shelves packed with brightly colored rectangular plastic pack-column blocks
    for s_i in range(5):
        sz = 180 + s_i * 190
        shelf = s3d.at(s3d.material(s3d.box(f"tobacco_shelf_{s_i+1}", 1144, 260, 16), *CABINET_BLACK), x=0, y=0, z=sz)
        parts.append(shelf)
        for b_i in range(6):
            bx = -470 + b_i * 188
            mat = PACK_COLS[(s_i + b_i) % len(PACK_COLS)]
            pack = s3d.at(
                s3d.material(s3d.box(f"pack_column_{s_i+1}_{b_i+1}", 156, 210, 126), *mat),
                x=bx, y=10, z=sz + 16,
            )
            parts.append(pack)

    # Twin frosted-glass security doors with chrome handles hinged via `tobacco_cover_l` & `tobacco_cover_r`
    door_l_pane = s3d.at(s3d.material(s3d.box("door_l_frosted_glass", 568, 12, 1040), *GLASS), x=-286, y=-144, z=30)
    door_l_handle = s3d.at(s3d.material(s3d.box("door_l_chrome_handle", 18, 22, 160), *CHROME), x=-24, y=-156, z=470)
    door_l = s3d.group("tobacco_door_left_group", door_l_pane, door_l_handle)

    door_r_pane = s3d.at(s3d.material(s3d.box("door_r_frosted_glass", 568, 12, 1040), *GLASS), x=286, y=-144, z=30)
    door_r_handle = s3d.at(s3d.material(s3d.box("door_r_chrome_handle", 18, 22, 160), *CHROME), x=24, y=-156, z=470)
    door_r = s3d.group("tobacco_door_right_group", door_r_pane, door_r_handle)

    hinge_l = s3d.joint(
        "tobacco_cover_l",
        door_l,
        on=s3d.bbox(left_w, "-Y"),
        kind="revolute",
        axis="-Z",
        range=(0, 105),
    )
    hinge_r = s3d.joint(
        "tobacco_cover_r",
        door_r,
        on=s3d.bbox(right_w, "-Y"),
        kind="revolute",
        axis="Z",
        range=(0, 105),
    )
    parts.extend([hinge_l, hinge_r])

    return s3d.assembly("bodega_tobacco_overhead_rack", *parts)
