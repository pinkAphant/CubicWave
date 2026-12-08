"""Pigeonhole Scroll Cubby Unit 980x340x1240 mm seated at z=0: pine 4x4 rack stuffed with rolled parchment scrolls tied in crimson ribbon."""
import sand3d as s3d

PINE = ("pine", "#8E6840")
SCROLL = ("fabric", "#E8DEC8")
RIBBON = ("fabric", "#9E2A2B")

W, D, H = 980, 340, 1240
T = 24


def build():
    parts = []
    # outer carcass: two side panels, top, bottom, back
    parts.append(s3d.at(s3d.material(s3d.box("side_panel_l", T, D, H), *PINE), x=-(W // 2 - T // 2), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("side_panel_r", T, D, H), *PINE), x=(W // 2 - T // 2), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("top_panel", W - 2 * T, D, T), *PINE), z=H - T))
    parts.append(s3d.at(s3d.material(s3d.box("bottom_panel", W - 2 * T, D, T), *PINE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("back_panel", W - 2 * T, T, H - 2 * T), *PINE), y=D // 2 - T // 2, z=T))

    # 3 interior shelves splitting the cavity into 4 rows
    inner_w = W - 2 * T
    for i in range(1, 4):
        zc = round(T + i * (H - 2 * T) / 4) - T // 2
        parts.append(s3d.at(s3d.material(s3d.box(f"shelf_{i}", inner_w, D - T, T), *PINE), y=-T // 2, z=zc))

    # 3 vertical dividers (one per row) splitting each row into 4 pigeonholes
    for i in range(4):
        z0 = T + i * (H - 2 * T) // 4 + T // 2
        row_h = (H - 2 * T) // 4 - T
        for j, dx in enumerate((-inner_w // 4, 0, inner_w // 4)):
            parts.append(s3d.at(s3d.material(s3d.box(f"divider_{i}_{j}", T, D - T, row_h), *PINE), x=dx, y=-T // 2, z=z0))

    # rolled parchment scrolls lying in the pigeonholes, tied with crimson ribbon
    with s3d.facets(8):
        for i in range(4):
            z0 = T + i * (H - 2 * T) // 4 + T // 2
            for j, dx in enumerate((-3 * inner_w // 8, -inner_w // 8, inner_w // 8, 3 * inner_w // 8)):
                if (i + j) % 2 == 0:
                    continue
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"scroll_{i}_{j}", 56, 190), *SCROLL), x=dx, y=-40, z=z0 + 28, ry=90))
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"ribbon_{i}_{j}", 62, 26), *RIBBON), x=dx + 95, y=-40, z=z0 + 28, ry=90))

    return s3d.assembly("apothecary_scroll_cubby_unit", *parts)
