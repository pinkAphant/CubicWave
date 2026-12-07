"""Mechanic aerosol spray-can and shop-rag organizer tray holding 5 cans."""
import sand3d as s3d

TRAY_RED = ("painted_metal", "#C62E28")
RAG_RED = ("fabric", "#B82924")
CAN_SPECS = [
    ("wd_blue", ("painted_metal", "#2858A6"), ("plastic", "#E5B53E"), -132, -44),
    ("brake_red", ("painted_metal", "#D6342C"), ("plastic", "#22252A"), -56, -44),
    ("primer_grey", ("painted_metal", "#8C9298"), ("plastic", "#60666C"), 20, -44),
    ("carb_green", ("painted_metal", "#2F7D4E"), ("plastic", "#E2E6EC"), -94, 42),
    ("lube_yellow", ("painted_metal", "#DFAC32"), ("plastic", "#C62E28"), -18, 42),
]


def build():
    # Lipped steel tray (360 x 180 x 40 mm)
    base = s3d.at(s3d.material(s3d.box("tray_floor", 360, 180, 12), *TRAY_RED), z=0)
    wall_f = s3d.at(s3d.material(s3d.box("tray_wall_front", 360, 12, 28), *TRAY_RED), y=-84, z=12)
    wall_b = s3d.at(s3d.material(s3d.box("tray_wall_back", 360, 12, 28), *TRAY_RED), y=84, z=12)
    wall_l = s3d.at(s3d.material(s3d.box("tray_wall_left", 12, 156, 28), *TRAY_RED), x=-174, z=12)
    wall_r = s3d.at(s3d.material(s3d.box("tray_wall_right", 12, 156, 28), *TRAY_RED), x=174, z=12)
    rag = s3d.at(s3d.material(s3d.box("folded_shop_rag", 116, 86, 32), *RAG_RED), x=98, y=28, z=12)
    parts = [base, wall_f, wall_b, wall_l, wall_r, rag]

    with s3d.facets(10):
        for name, body_mat, cap_mat, cx, cy in CAN_SPECS:
            can = s3d.at(s3d.material(s3d.cylinder(f"can_{name}", 66, 186), *body_mat), x=cx, y=cy, z=12)
            cap = s3d.at(s3d.material(s3d.cylinder(f"cap_{name}", 56, 32), *cap_mat), x=cx, y=cy, z=198)
            parts.extend([can, cap])

    return s3d.assembly("garage_spray_cans_tray", *parts)
