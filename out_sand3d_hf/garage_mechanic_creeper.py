"""Low rolling under-car mechanic creeper board with 6 casters, padded deck, and headrest."""
import sand3d as s3d

STEEL = ("steel", "#282C32")
LEATHER = ("leather", "#C42C28")
RUBBER = ("rubber", "#181A1E")

W, D, H = 440, 1020, 110


def build():
    parts = []
    # 6 small black rubber casters at z=0 .. 44
    with s3d.facets(8):
        for side, cx in (("left", -186), ("right", 186)):
            for idx, cy in enumerate((-420, 0, 420)):
                fork = s3d.at(
                    s3d.material(s3d.box(f"caster_bracket_{side}_{idx+1}", 28, 28, 24), *STEEL),
                    x=cx, y=cy, z=28,
                )
                wheel = s3d.at(
                    s3d.material(s3d.cylinder(f"caster_wheel_{side}_{idx+1}", 42, 20), *RUBBER),
                    x=cx - 10, y=cy, z=21, ry=90,
                )
                parts.extend([fork, wheel])

    # Dark steel perimeter tube frame at z=46 .. 68 (440 x 1020)
    rail_l = s3d.at(s3d.material(s3d.box("frame_rail_left", 24, 1020, 22), *STEEL), x=-208, y=0, z=46)
    rail_r = s3d.at(s3d.material(s3d.box("frame_rail_right", 24, 1020, 22), *STEEL), x=208, y=0, z=46)
    rail_f = s3d.at(s3d.material(s3d.box("frame_rail_front", 396, 24, 22), *STEEL), x=0, y=-498, z=46)
    rail_b = s3d.at(s3d.material(s3d.box("frame_rail_back", 396, 24, 22), *STEEL), x=0, y=498, z=46)
    cross_1 = s3d.at(s3d.material(s3d.box("frame_crossbar_1", 396, 24, 18), *STEEL), x=0, y=-220, z=48)
    cross_2 = s3d.at(s3d.material(s3d.box("frame_crossbar_2", 396, 24, 18), *STEEL), x=0, y=220, z=48)
    parts.extend([rail_l, rail_r, rail_f, rail_b, cross_1, cross_2])

    # Red padded leather contoured torso deck cushion (z=62..92) + thick headrest pillow (z=88..110)
    deck = s3d.at(s3d.material(s3d.box("torso_deck_cushion", 356, 900, 30), *LEATHER), x=0, y=-10, z=62)
    headrest = s3d.at(s3d.material(s3d.box("padded_headrest_pillow", 260, 160, 22), *LEATHER), x=0, y=360, z=88)
    parts.extend([deck, headrest])

    # Twin side bolt trays along mid-frame
    for side, tx in (("left", -182), ("right", 182)):
        tray = s3d.at(s3d.material(s3d.box(f"side_bolt_tray_{side}", 42, 180, 18), *STEEL), x=tx, y=60, z=56)
        parts.append(tray)

    return s3d.assembly("garage_mechanic_creeper", *parts)
