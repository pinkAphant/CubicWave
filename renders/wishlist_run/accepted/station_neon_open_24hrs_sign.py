"""station_neon_open_24hrs_sign — 840x180x520 mm retro gas-station OPEN 24 HRS neon window box.

`painted_metal` (#242628) housing with `light` (#ff3848) and `light` (#42e8ff) neon tube bars
behind `glass` (#d8eef4) (`s3d.facets(8)`).
"""
import sand3d as s3d

METAL = ("painted_metal", "#242628")
NEON_RED = ("light", "#ff3848")
NEON_CYAN = ("light", "#42e8ff")
GLASS = ("glass", "#d8eef4")


def build():
    parts = []
    # housing: back panel + top/bottom rails + side cheeks
    parts.append(s3d.material(s3d.box("housing_back", 840, 24, 520), *METAL))
    parts.append(s3d.at(s3d.material(s3d.box("housing_top", 840, 156, 40), *METAL), z=480))
    parts.append(s3d.at(s3d.material(s3d.box("housing_bottom", 840, 156, 40), *METAL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("housing_cheek_l", 40, 156, 440), *METAL), x=-400, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("housing_cheek_r", 40, 156, 440), *METAL), x=400, z=40))
    # neon tube bars: OPEN letters (red) + 24 HRS bar (cyan)
    with s3d.facets(8):
        for i, x in enumerate((-280, -140, 0, 140, 280)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"neon_open_{i}", 26, 300), *NEON_RED),
                                x=x, y=-40, z=110, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("neon_24hrs", 26, 560), *NEON_CYAN),
                            x=-280, y=-40, z=330, ry=90))
    # glass pane
    parts.append(s3d.at(s3d.material(s3d.box("glass_pane", 760, 12, 440), *GLASS), y=-72, z=40))
    return s3d.assembly("station_neon_open_24hrs_sign", *parts)
