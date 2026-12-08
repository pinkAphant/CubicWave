"""Entryway harvest console table with X-brace, woven baskets, and pitcher."""
import sand3d as s3d

PINE = ("pine", "#8F633A")
OAK = ("oak", "#A67844")
CERAMIC = ("ceramic", "#EAE4D4")
LEAF = ("leaf", "#C84A24")

WIDTH = 1350
DEPTH = 380
HEIGHT = 840


def build():
    parts = []
    # Four pine legs (60x60x760) at z=0..760
    for lx in (-645, 645):
        for ly in (-160, 160):
            parts.append(s3d.at(s3d.material(s3d.box(f"console_leg_{lx}_{ly}", 60, 60, 760), *PINE), x=lx, y=ly, z=0))

    # Lower slatted shelf at z=220..250
    for sy in (-120, 0, 120):
        parts.append(s3d.at(s3d.material(s3d.box(f"lower_slat_{sy}", WIDTH - 120, 80, 30), *PINE), y=sy, z=220))

    # X-brace side stretchers at z=420..450
    parts.append(s3d.at(s3d.material(s3d.box("x_brace_left", 40, 320, 30), *PINE), x=-645, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("x_brace_right", 40, 320, 30), *PINE), x=645, z=420))

    # Upper pine tabletop at z=760..800
    parts.append(s3d.at(s3d.material(s3d.box("console_top", WIDTH, DEPTH, 40), *PINE), z=760))

    # Two oak woven baskets on lower shelf (z=250..430)
    with s3d.facets(8):
        for bx in (-380, 380):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"basket_{bx}", 260, 180), *OAK), x=bx, z=250))

    # Ceramic pitcher (d=180, h=220) + leaf branches reaching z=840
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pitcher_body", 180, 220), *CERAMIC), x=0, z=800))
        parts.append(s3d.at(s3d.material(s3d.box("branch_1", 20, 20, 120), *LEAF), x=-30, z=720, ry=-15))
        parts.append(s3d.at(s3d.material(s3d.box("branch_2", 20, 20, 120), *LEAF), x=30, z=720, ry=15))

    return s3d.assembly("sd_pilgrim_table_console_thankful_entry", *parts)
