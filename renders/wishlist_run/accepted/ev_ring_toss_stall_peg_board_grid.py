"""Stylized low-poly ring toss stall with pegboard backwall, 20 pegs, counter, and pennant banner."""
import sand3d as s3d

BLUE = ("painted_metal", "#2668A8")
BIRCH = ("birch", "#DFD2B5")
RED = ("painted_metal", "#D6342C")
YELLOW = ("painted_metal", "#F2C14E")
TEAL = ("painted_metal", "#2A9D8F")
WHITE = ("painted_metal", "#F4F6F8")


def build():
    parts = []
    # Counter shelf at z=0..900 (2200 x 600 x 900)
    counter = s3d.at(s3d.material(s3d.box("counter_shelf", 2200, 600, 900), *BLUE), y=-350, z=0)
    parts.append(counter)

    # Angled pegboard backwall (2200 x 120 x 1500) at y=+590, z=900..2400
    backwall = s3d.at(s3d.material(s3d.box("pegboard_backwall", 2200, 120, 1500), *BLUE), y=590, z=900)
    parts.append(backwall)

    # 20 wooden birch target pegs (4 rows x 5 cols) on backwall front (y=530)
    with s3d.facets(8):
        for row in range(4):
            pz = 1080 + row * 320
            for col in range(5):
                px = -840 + col * 420
                peg = s3d.at(
                    s3d.material(s3d.cylinder(f"target_peg_{row}_{col}", 44, 110), *BIRCH),
                    x=px,
                    y=530,
                    z=pz,
                    rx=90,
                )
                parts.append(peg)

    # Overhead pennant banner across top (z=2220..2400)
    banner_bar = s3d.at(s3d.material(s3d.box("banner_bar", 2200, 40, 40), *BIRCH), y=590, z=2220)
    parts.append(banner_bar)
    pennant_colors = [RED, YELLOW, TEAL, WHITE, RED, YELLOW, TEAL, WHITE, RED, YELLOW]
    for i, mat in enumerate(pennant_colors):
        px = -990 + i * 220
        flag = s3d.at(s3d.material(s3d.box(f"pennant_{i}", 160, 20, 140), *mat), x=px, y=590, z=2260)
        parts.append(flag)

    return s3d.assembly("ev_ring_toss_stall_peg_board_grid", *parts)
