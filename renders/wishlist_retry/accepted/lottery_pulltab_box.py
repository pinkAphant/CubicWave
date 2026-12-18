"""Clear glass bar-counter pull-tab lottery dispenser box with gold header."""
import sand3d as s3d

GLASS = ("glass", "#d8eef4")
GOLD = ("painted_metal", "#d8a428")
DARK = ("painted_metal", "#22262c")


def build():
    parts = []
    # Clear glass base tray (380 x 260 x 220 at z=0)
    base_tray = s3d.at(s3d.material(s3d.box("glass_base_tray", 380, 260, 220), *GLASS), z=0)
    parts.append(base_tray)

    # Gold header block (380 x 260 x 200 at z=220 -> 420)
    header = s3d.at(s3d.material(s3d.box("gold_header_block", 380, 260, 200), *GOLD), z=220)
    parts.append(header)

    # Two dark ticket chutes on front (-Y)
    for i, cx in enumerate((-90, 90)):
        chute = s3d.at(
            s3d.material(s3d.box(f"ticket_chute_{i}", 64, 16, 48), *DARK),
            x=cx,
            y=-132,
            z=300,
        )
        parts.append(chute)

    return s3d.assembly("lottery_pulltab_box", *parts)
