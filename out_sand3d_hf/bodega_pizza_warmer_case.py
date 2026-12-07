"""Countertop heated 4-sided glass pizza warmer with rotating racks and hinged door."""
import math
import sand3d as s3d

RED = ("painted_metal", "#B82E28")
CHROME = ("chrome", "#D4DCE2")
GLASS = ("glass", "#E4F2F6")
BULB = ("light", "#FFCC66")
PIZZA = ("foam", "#E6B03C")

WIDTH = 480
DEPTH = 480
HEIGHT = 680


def build():
    parts = []
    # Red heated base box (z=0..120) and matching top header cap (z=600..680)
    base_box = s3d.at(s3d.material(s3d.box("warmer_base_box", WIDTH, DEPTH, 120), *RED), z=0)
    top_cap = s3d.at(s3d.material(s3d.box("warmer_top_cap", WIDTH, DEPTH, 80), *RED), z=600)
    parts.extend([base_box, top_cap])

    # Warm glowing interior ceiling bulb
    with s3d.facets(8):
        bulb = s3d.at(s3d.material(s3d.sphere("warmer_ceiling_bulb", 44), *BULB), z=564)
        parts.append(bulb)

    # 4 chrome corner posts (z=120..600)
    for px in (-226, 226):
        for py in (-226, 226):
            post = s3d.at(
                s3d.material(s3d.box(f"warmer_post_{px}_{py}", 28, 28, 480), *CHROME),
                x=px,
                y=py,
                z=120,
            )
            parts.append(post)

    # 3 fixed clear glass walls (left, right, back)
    glass_l = s3d.at(s3d.material(s3d.box("warmer_glass_left", 10, 424, 480), *GLASS), x=-226, z=120)
    glass_r = s3d.at(s3d.material(s3d.box("warmer_glass_right", 10, 424, 480), *GLASS), x=226, z=120)
    glass_b = s3d.at(s3d.material(s3d.box("warmer_glass_back", 424, 10, 480), *GLASS), y=226, z=120)
    parts.extend([glass_l, glass_r, glass_b])

    # Center chrome carousel shaft + 3 circular racks holding pizza slice wedges
    with s3d.facets(12):
        shaft = s3d.at(s3d.material(s3d.cylinder("warmer_carousel_shaft", 24, 480), *CHROME), z=120)
        parts.append(shaft)
        for r_idx, rz in enumerate([190, 320, 450]):
            rack = s3d.at(s3d.material(s3d.cylinder(f"warmer_pizza_rack_{r_idx + 1}", 360, 12), *CHROME), z=rz)
            parts.append(rack)
            for s_idx in range(3):
                ang = s_idx * 120 + r_idx * 30
                rad = math.radians(ang)
                sx = int(round(92 * math.cos(rad)))
                sy = int(round(92 * math.sin(rad)))
                slice_w = s3d.at(
                    s3d.material(s3d.wedge(f"pizza_slice_{r_idx}_{s_idx}", 90, 110, 22), *PIZZA),
                    x=sx,
                    y=sy,
                    z=rz + 10,
                    rz=ang,
                )
                parts.append(slice_w)

    # Front framed glass access door hinged via warmer_door
    door_stile_l = s3d.at(s3d.material(s3d.box("warmer_door_stile_l", 24, 16, 470), *CHROME), x=-198, y=-228, z=125)
    door_stile_r = s3d.at(s3d.material(s3d.box("warmer_door_stile_r", 24, 16, 470), *CHROME), x=198, y=-228, z=125)
    door_rail_b = s3d.at(s3d.material(s3d.box("warmer_door_rail_b", 372, 16, 24), *CHROME), y=-228, z=125)
    door_rail_t = s3d.at(s3d.material(s3d.box("warmer_door_rail_t", 372, 16, 24), *CHROME), y=-228, z=571)
    door_pane = s3d.at(s3d.material(s3d.box("warmer_door_glass", 372, 10, 422), *GLASS), y=-228, z=149)
    door_grp = s3d.group("warmer_door_group", door_stile_l, door_stile_r, door_rail_b, door_rail_t, door_pane)
    door_joint = s3d.joint(
        "warmer_door",
        door_grp,
        on=s3d.bbox(base_box, "-X-Y"),
        kind="revolute",
        axis="-Z",
        range=(0, 110),
    )
    parts.append(door_joint)

    return s3d.assembly("bodega_pizza_warmer_case", *parts)
