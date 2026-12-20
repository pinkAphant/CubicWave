"""Midnight navy and hot pink octagonal valet kiosk booth."""
import sand3d as s3d

NAVY = ("painted_metal", "#1B2440")
PINK = ("painted_metal", "#FF4D8D")
GLASS = ("glass", "#88CCE8")
STEEL = ("steel", "#2A2E35")
CHROME = ("chrome", "#D8E0E6")

WIDTH = 1200
DEPTH = 1200
HEIGHT = 2200


def build():
    parts = []
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("octagonal_base", 1200, 120), *NAVY), z=0)
        counter = s3d.at(s3d.material(s3d.cylinder("octagonal_counter", 1120, 80), *CHROME), z=960)
        roof = s3d.at(s3d.material(s3d.cylinder("octagonal_roof", 1200, 120), *PINK), z=2080)
        parts.extend([base, counter, roof])

    for i, (px, py) in enumerate([(-420, -420), (420, -420), (-420, 420), (420, 420)]):
        post = s3d.at(s3d.material(s3d.box(f"corner_post_{i}", 80, 80, 1960), *NAVY), x=px, y=py, z=120)
        parts.append(post)

    for i, (gx, gy, gw, gd) in enumerate([
        (0, -480, 760, 20),
        (0, 480, 760, 20),
        (-480, 0, 20, 760),
        (480, 0, 20, 760),
    ]):
        glass = s3d.at(s3d.material(s3d.box(f"glass_panel_{i}", gw, gd, 760), *GLASS), x=gx, y=gy, z=1040)
        parts.append(glass)

    return s3d.assembly("vice_malibu_valet_booth", *parts)
