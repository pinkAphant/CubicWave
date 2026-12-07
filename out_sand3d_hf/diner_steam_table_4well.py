"""Commercial 4-well stainless hot-food bain-marie steam table with oak board and sneeze guard."""
import sand3d as s3d

BRUSHED = ("brushed_steel", "#C0C8CE")
PAN_STEEL = ("brushed_steel", "#D4DAE0")
OAK = ("oak", "#B8864E")
FOOD_WARM = ("ceramic", "#D88C3A")
FOOD_GREEN = ("moss", "#5B8442")
GLASS = ("glass", "#E0F2F6")
CHROME = ("chrome", "#D2D8E0")

W, D, H = 1520, 820, 1280


def build():
    parts = []
    # Open-leg brushed_steel frame (z=0..680)
    with s3d.facets(8):
        for idx, (lx, ly) in enumerate(((-710, -290), (710, -290), (-710, 290), (710, 290))):
            leg = s3d.at(s3d.material(s3d.cylinder(f"frame_leg_{idx+1}", 42, 684), *BRUSHED), x=lx, y=ly, z=0)
            parts.append(leg)

    # Lower tray shelf (z=220..250)
    tray_shelf = s3d.at(s3d.material(s3d.box("lower_tray_shelf", 1440, 600, 30), *BRUSHED), x=0, y=0, z=220)
    parts.append(tray_shelf)

    # Insulated steam tank body (z=680..880, 1520 x 680 x 200)
    tank = s3d.at(s3d.material(s3d.box("steam_tank_body", 1520, 680, 200), *BRUSHED), x=0, y=40, z=680)
    parts.append(tank)

    # 4 brushed_steel hotel pans sitting proud on top deck + warm food slabs inside
    for p_i in range(4):
        px = -534 + p_i * 356
        pan = s3d.at(s3d.material(s3d.box(f"hotel_pan_{p_i+1}", 310, 520, 18), *PAN_STEEL), x=px, y=40, z=880)
        f_mat = FOOD_WARM if p_i % 2 == 0 else FOOD_GREEN
        food = s3d.at(s3d.material(s3d.box(f"food_slab_{p_i+1}", 280, 488, 12), *f_mat), x=px, y=40, z=894)
        parts.extend([pan, food])

    # Front removable oak serving board ledge (y=-440..-260, inset 4 mm on X)
    oak_board = s3d.at(s3d.material(s3d.box("oak_serving_board", 1512, 180, 32), *OAK), x=0, y=-350, z=840)
    parts.append(oak_board)

    # Angled clear glass sneeze guard canopy on chrome posts (z=880..1280)
    with s3d.facets(8):
        for side, px in (("left", -710), ("right", 710)):
            post_f = s3d.at(s3d.material(s3d.cylinder(f"sneeze_post_f_{side}", 24, 340), *CHROME), x=px, y=-220, z=880)
            post_b = s3d.at(s3d.material(s3d.cylinder(f"sneeze_post_b_{side}", 24, 390), *CHROME), x=px, y=140, z=880)
            parts.extend([post_f, post_b])

    glass_top = s3d.at(s3d.material(s3d.box("sneeze_guard_top", 1480, 380, 12), *GLASS), x=0, y=-40, z=1268)
    glass_front = s3d.at(s3d.material(s3d.box("sneeze_guard_front", 1480, 12, 220), *GLASS), x=0, y=-246, z=1070, rx=-18)
    parts.extend([glass_top, glass_front])

    return s3d.assembly("diner_steam_table_4well", *parts)
