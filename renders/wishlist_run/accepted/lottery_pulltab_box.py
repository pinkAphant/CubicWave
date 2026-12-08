"""Clear glass bar-counter pull-tab lottery dispenser box with gold header."""
import sand3d as s3d

GLASS = ("glass", "#d8eef4")
GOLD = ("painted_metal", "#d8a428")
DARK = ("painted_metal", "#22262c")


def build():
    parts = []
    # Clear glass box base (380 x 260 x 320) hollowed inside
    outer_box = s3d.at(s3d.box("dispenser_glass_box", 380, 260, 320), z=0)
    inner_box = s3d.at(s3d.box("dispenser_glass_cavity", 356, 236, 300), z=12)
    parts.append(s3d.material(s3d.cut(outer_box, inner_box), *GLASS))

    # Gold header cap (z=320..380)
    header = s3d.at(s3d.box("gold_header_cap", 380, 260, 60), z=320)
    parts.append(s3d.material(header, *GOLD))

    # Twin ticket chutes on top (z=380..420)
    for i, cx in enumerate((-90, 90)):
        chute = s3d.at(s3d.box(f"ticket_chute_{i}", 110, 140, 40), x=cx, z=380)
        parts.append(s3d.material(chute, *DARK))

    return s3d.assembly("lottery_pulltab_box", *parts)
