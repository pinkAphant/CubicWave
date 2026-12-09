"""Gothic coffin cabinet bar with hinged front door and interior bottle racks."""
import sand3d as s3d

BLACK = ("painted_metal", "#1E2024")
BRASS = ("brass", "#C99838")
GLASS = ("glass", "#D8EEF2")
BOTTLE = ("glass", "#2E6B42")

WIDTH = 620
DEPTH = 380
HEIGHT = 1650


def build():
    parts = []
    # Matte-black coffin carcass (open front)
    back = s3d.at(s3d.material(s3d.box("coffin_back", WIDTH, 24, HEIGHT), *BLACK), y=DEPTH // 2 - 12, z=0)
    side_l = s3d.at(s3d.material(s3d.box("coffin_side_l", 24, DEPTH - 24, HEIGHT), *BLACK), x=-(WIDTH // 2 - 12), y=-12, z=0)
    side_r = s3d.at(s3d.material(s3d.box("coffin_side_r", 24, DEPTH - 24, HEIGHT), *BLACK), x=WIDTH // 2 - 12, y=-12, z=0)
    top = s3d.at(s3d.material(s3d.box("coffin_top", WIDTH - 48, DEPTH - 24, 24), *BLACK), y=-12, z=HEIGHT - 24)
    bot = s3d.at(s3d.material(s3d.box("coffin_bot", WIDTH - 48, DEPTH - 24, 24), *BLACK), y=-12, z=0)
    parts.extend([back, side_l, side_r, top, bot])

    # Interior bottle shelves + glass bottles
    for sz in (420, 820, 1220):
        shelf = s3d.at(s3d.material(s3d.box(f"bottle_shelf_{sz}", WIDTH - 48, DEPTH - 48, 16), *BLACK), y=-12, z=sz)
        parts.append(shelf)
        for bx in (-180, -60, 60, 180):
            bottle = s3d.at(s3d.material(s3d.box(f"bottle_{sz}_{bx}", 48, 48, 180), *BOTTLE), x=bx, y=-40, z=sz + 16)
            parts.append(bottle)

    # Full-height hinged front door with brass bat-wing handle
    door_panel = s3d.at(s3d.material(s3d.box("coffin_door_panel", WIDTH - 48, 24, HEIGHT - 48), *BLACK), y=-(DEPTH // 2) + 12, z=24)
    door_glass = s3d.at(s3d.material(s3d.box("coffin_door_glass", 320, 12, 680), *GLASS), y=-(DEPTH // 2) + 2, z=620)
    handle = s3d.at(s3d.material(s3d.box("bat_wing_handle", 120, 24, 48), *BRASS), x=180, y=-(DEPTH // 2) - 4, z=820)
    door_grp = s3d.group("coffin_door_group", door_panel, door_glass, handle)
    parts.append(s3d.joint("coffin_door_hinge", door_grp, on=s3d.bbox(side_l, "+X-Z"), kind="revolute", axis="Z", range=(0, 105)))

    return s3d.assembly("sd_coffin_shelf_hinged_lid_liquor_bar", *parts)
