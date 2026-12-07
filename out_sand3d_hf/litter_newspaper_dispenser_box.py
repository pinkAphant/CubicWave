"""litter_newspaper_dispenser_box — 520x460x1260 mm coin-op sidewalk newspaper vending box.

Weighted dark steel pedestal base (z=0..420), bright-blue painted_metal hollow dispenser
cabinet (z=420..1100) holding an interior cream newspaper stack, upper coin-slot header
turret (z=1100..1260) with chrome coin return, and a real front pull-down metal-and-glass
viewing door with chrome bar handle on joint dispense_door_hinge (revolute X, 0..85 deg).
Materials: steel, painted_metal, glass, chrome, ceramic.
"""
import sand3d as s3d

STEEL = ("steel", "#3a3d40")
BLUE = ("painted_metal", "#1d5fae")
GLASS = ("glass", "#bcd2da")
CHROME = ("chrome", "#d6dadd")
PAPER = ("ceramic", "#efe9d8")

BASE_H = 420
CAB_H = 680
HEAD_H = 160
W, D = 520, 400
DOOR_W, DOOR_H = 480, 560


def build():
    parts = []
    base = s3d.chamfer(s3d.box("pedestal_base", 460, 420, BASE_H), 8)
    parts.append(s3d.material(s3d.at(base, z=0), *STEEL))

    # hollow blue cabinet, open at the front (-Y)
    cab = s3d.at(s3d.box("dispenser_cabinet", W, D, CAB_H), z=BASE_H)
    cavity = s3d.at(s3d.box("cabinet_cavity", W - 60, D, CAB_H - 60), y=-20, z=BASE_H + 30)
    cab = s3d.cut(cab, cavity)
    parts.append(s3d.material(cab, *BLUE))

    # interior stack of cream newspapers
    stack = s3d.box("newspaper_stack", W - 90, D - 90, 300)
    parts.append(s3d.material(s3d.at(stack, y=0, z=BASE_H + 30), *PAPER))

    # upper coin-slot header turret with chrome coin return and slot face
    head = s3d.at(s3d.box("header_turret", W, D, HEAD_H), z=BASE_H + CAB_H)
    slot = s3d.at(s3d.box("coin_slot_cut", 80, 40, 14), y=-160, z=BASE_H + CAB_H + HEAD_H - 14)
    head = s3d.cut(head, slot)
    parts.append(s3d.material(head, *BLUE))
    coin_return = s3d.box("coin_return_cup", 90, 50, 60)
    parts.append(s3d.material(
        s3d.at(coin_return, x=150, y=-225, z=BASE_H + CAB_H + 40), *CHROME))
    coin_face = s3d.cylinder("coin_slot_face", 70, 12)
    parts.append(s3d.material(
        s3d.at(coin_face, x=-120, y=-200, z=BASE_H + CAB_H + 80, rx=90), *CHROME))

    # front pull-down door with glass viewing pane and chrome bar handle
    door = s3d.at(s3d.box("dispense_door", DOOR_W, 16, DOOR_H), y=-208, z=BASE_H + 40)
    win = s3d.at(s3d.box("door_window_cut", DOOR_W - 120, 40, DOOR_H - 180), y=-208, z=BASE_H + 160)
    door = s3d.cut(door, win)
    door = s3d.material(door, *BLUE)
    pane = s3d.box("door_glass_pane", DOOR_W - 120, 10, DOOR_H - 180)
    pane = s3d.at(pane, y=-208, z=BASE_H + 160)
    pane = s3d.material(pane, *GLASS)
    handle = s3d.cylinder("door_bar_handle", 20, DOOR_W - 60)
    handle = s3d.at(handle, x=-(DOOR_W - 60) / 2, y=-222, z=BASE_H + 70, ry=90)
    handle = s3d.material(handle, *CHROME)
    posts = []
    for sx in (-1, 1):
        post = s3d.cylinder(f"handle_post_{'l' if sx < 0 else 'r'}", 20, 24)
        post = s3d.at(post, x=sx * (DOOR_W / 2 - 60), y=-214, z=BASE_H + 70, rx=90)
        posts.append(s3d.material(post, *CHROME))
    leaf = s3d.group("dispense_door_leaf", door, pane, handle, *posts)
    s3d.joint("dispense_door_hinge", leaf, on=s3d.bbox(cab, "-Y-Z"),
              kind="revolute", axis="X", range=(0, 85))
    parts.append(leaf)
    return s3d.assembly("litter_newspaper_dispenser_box", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/litter_newspaper_dispenser_box.glb")
