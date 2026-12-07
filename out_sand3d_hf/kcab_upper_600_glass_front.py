"""600mm glass-front display upper wall cabinet 600x350x760mm (base z=1350)."""
import sand3d as s3d

W, D, H = 600, 350, 760
T = 16
Z0 = 1350
OAK = ("oak", "#A67948")
GLASS = ("glass", "#D8EAF0")


def _b(name, w, d, h, mat, x=0, y=0, z=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat), x=x, y=y, z=z)


def build():
    p = []
    p.append(_b("back_panel", W - 2 * T - 8, T, H - 16, OAK, y=D / 2 - T / 2,
                z=Z0 + 8))
    for sx, tag in ((-1, "l"), (1, "r")):
        p.append(_b(f"side_panel_{tag}", T, D - T, H - 32, OAK,
                    x=sx * (W / 2 - T / 2), z=Z0 + 16))
    p.append(_b("top_panel", W - 2 * T + 8, D - T, 16, OAK, z=Z0 + H - 16))
    p.append(_b("bottom_panel", W - 2 * T + 8, D - T, 16, OAK, z=Z0))
    for i, z in enumerate((20, 265)):
        p.append(_b(f"display_shelf_{i}", W - 2 * T - 16, D - T - 12, 12,
                    OAK, z=Z0 + z))

    # mullioned oak-frame door with inset clear glass pane
    door = []
    y_door, st, w, h = -151, 40, W - 8, H - 8
    z0 = Z0 + 4
    for sx, tag in ((-1, "l"), (1, "r")):
        door.append(_b(f"door_stile_{tag}", st, 24, h, OAK,
                       x=sx * (w / 2 - st / 2), y=y_door, z=z0))
    door.append(_b("door_rail_bottom", w - 2 * st + 8, 24, st, OAK,
                   y=y_door, z=z0 + 5))
    door.append(_b("door_rail_top", w - 2 * st + 8, 24, st, OAK,
                   y=y_door, z=z0 + h - st - 5))
    door.append(_b("door_mullion_v", 16, 12, h - 2 * st - 20, OAK,
                   y=-157, z=z0 + 60))
    door.append(_b("door_mullion_h", w - 2 * st - 20, 12, 16, OAK,
                   y=-155, z=z0 + 60 + (h - 2 * st - 20) // 2))
    door.append(_b("door_glass_pane", w - 2 * st - 20, 8, h - 2 * st - 20,
                   GLASS, y=-145, z=z0 + 50))
    hx, pc = w / 2 - 44, z0 + h / 2
    door.append(_b("door_pull_knob", 24, 12, 24, OAK, x=hx, y=-169, z=pc - 12))
    door = s3d.group("door_glass_leaf", *door)
    s3d.joint("door_glass", door, on=s3d.bbox(p[1], "-X-Z"),
              kind="revolute", axis="-Z", range=(0, 105))
    return s3d.assembly("kcab_upper_600_glass_front", *p, door)
