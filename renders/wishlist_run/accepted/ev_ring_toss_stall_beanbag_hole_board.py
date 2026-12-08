"""Stylized low-poly ring toss stall (beanbag hole board) seated at z=0."""
import sand3d as s3d

PINE = ("pine", "#C4965A")
TEAL = ("painted_metal", "#2A7B78")
RED = ("painted_metal", "#C9382E")
CREAM = ("painted_metal", "#F2E8CF")
DARK = ("painted_metal", "#22262C")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Three-tier angled clown-face target board with 3 cut scoring apertures
    for tier, (ty, tz, th) in enumerate([(0, 100, 120), (120, 520, 120), (240, 940, 120)]):
        board = s3d.at(s3d.material(s3d.box(f"target_board_t{tier}", 1800, 60, th), *PINE), y=ty, z=tz)
        for hx in (-520, 0, 520):
            cutter = s3d.at(s3d.extrude(f"hole_cut_{tier}_{hx}", s3d.polygon(12, 90), 120), x=hx, y=ty + 60, z=tz + th // 2 - 45, rx=90)
            board = s3d.cut(board, cutter)
        parts.append(board)

    # Side netcatcher posts & top canopy frame
    for sx in (-920, 920):
        parts.append(s3d.at(s3d.material(s3d.box(f"side_post_{sx}", 80, 80, 2300), *TEAL), x=sx, y=240, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("canopy_beam", 1920, 100, 80), *TEAL), y=240, z=2220))
    parts.append(s3d.at(s3d.material(s3d.box("canopy_roof", 2000, 1400, 60), *RED), y=0, z=2240))

    # Beanbag bin at base
    bin_box = s3d.at(s3d.material(s3d.box("beanbag_bin", 1200, 320, 100), *DARK), y=-200, z=0)
    parts.append(bin_box)
    with s3d.facets(8):
        for i, bx in enumerate((-360, -120, 120, 360)):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"beanbag_{i}", 90), *(RED if i % 2 == 0 else CREAM)), x=bx, y=-200, z=100))

    return s3d.assembly("ev_ring_toss_stall_beanbag_hole_board", *parts)
