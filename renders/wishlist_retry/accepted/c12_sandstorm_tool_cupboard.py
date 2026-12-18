"""Rust C12 sandstorm skin tool cupboard seated at z=0: desert tan (#c8b08a) and matte olive (#555d42) tall wooden tool cupboard with double doors, padlock latch, and blueprint cubby. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

WOOD = ("oak", "#c8b08a")
OLIVE = ("pine", "#555d42")
STEEL = ("brushed_steel", "#7f8c91")
LOCK = ("steel", "#3b4045")
PAPER = ("fabric", "#d8d0b8")

W, D, H = 800, 500, 1450


def build():
    parts = []
    # Hollowed cupboard carcass (open front at -Y)
    back = s3d.material(s3d.at(s3d.box("back", W, 40, H), y=D / 2 - 20, z=0), *WOOD)
    side_l = s3d.material(s3d.at(s3d.box("side_l", 40, D - 40, H), x=-(W / 2 - 20), y=-20, z=0), *WOOD)
    side_r = s3d.material(s3d.at(s3d.box("side_r", 40, D - 40, H), x=(W / 2 - 20), y=-20, z=0), *WOOD)
    top = s3d.material(s3d.at(s3d.box("top", W - 80, D - 40, 40), y=-20, z=H - 40), *WOOD)
    bot = s3d.material(s3d.at(s3d.box("bot", W - 80, D - 40, 40), y=-20, z=0), *WOOD)
    parts += [back, side_l, side_r, top, bot]

    # Interior shelves
    for z in (420, 860):
        shelf = s3d.material(s3d.at(s3d.box(f"shelf_{z}", W - 80, D - 60, 24), y=-10, z=z), *WOOD)
        parts.append(shelf)

    # Double doors with recessed olive panels and steel braces
    for sx in (-1, 1):
        door = s3d.material(s3d.at(s3d.box(f"door_{sx}", 340, 30, 1330), x=sx * 175, y=-225, z=60), *WOOD)
        panel = s3d.material(s3d.at(s3d.box(f"door_panel_{sx}", 260, 12, 1150), x=sx * 175, y=-244, z=150), *OLIVE)
        brace = s3d.material(s3d.at(s3d.box(f"door_brace_{sx}", 300, 16, 40), x=sx * 175, y=-248, z=680), *STEEL)
        parts += [door, panel, brace]

    # Padlock latch on the meeting stiles
    latch = s3d.material(s3d.at(s3d.box("padlock", 60, 40, 90), x=0, y=-260, z=700), *LOCK)
    parts.append(latch)

    # Blueprint cubby shelf on the right exterior side
    cubby = s3d.material(s3d.at(s3d.box("cubby", 120, 260, 240), x=W / 2 + 60, y=-60, z=620), *WOOD)
    sheet = s3d.material(s3d.at(s3d.box("blueprint", 90, 200, 12), x=W / 2 + 60, y=-60, z=860), *PAPER)
    parts += [cubby, sheet]

    return s3d.assembly("c12_sandstorm_tool_cupboard", *parts)
