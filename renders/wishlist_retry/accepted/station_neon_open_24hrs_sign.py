"""station_neon_open_24hrs_sign — 840x180x520 mm retro gas-station OPEN 24 HRS neon window box.

`painted_metal` (#242628) housing with `light` (#ff3848) and `light` (#42e8ff) neon tube bars behind
`glass` (#d8eef4) (`s3d.facets(8)`).
"""
import sand3d as s3d

W, D, H = 840, 180, 520
METAL = ("painted_metal", "#242628")
NEON_RED = ("light", "#ff3848")
NEON_CYAN = ("light", "#42e8ff")
GLASS = ("glass", "#d8eef4")


def build():
    parts = []
    housing = s3d.material(s3d.box("sign_housing", W, D, H), *METAL)
    parts.append(housing)
    # neon tube bars: OPEN letters (red) + 24 HRS bar (cyan), proud of the front face
    with s3d.facets(8):
        for i in range(4):
            parts.append(s3d.at(s3d.material(
                s3d.cylinder(f"open_letter_{i}", 20, 120), *NEON_RED),
                x=-300 + i * 200, y=-D / 2 - 10, z=200, rx=90))
        parts.append(s3d.at(s3d.material(
            s3d.cylinder("hrs_bar", 20, 560), *NEON_CYAN),
            x=0, y=-D / 2 - 10, z=380, ry=90))
    pane = s3d.material(s3d.box("front_glass_pane", W - 40, 12, H - 40), *GLASS)
    parts.append(s3d.at(pane, y=-D / 2 - 4, z=20))
    return s3d.assembly("station_neon_open_24hrs_sign", *parts)
