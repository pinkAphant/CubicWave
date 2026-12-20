"""Aged brass and cast iron pitched glass-and-frame rooftop skylight monitor."""
import sand3d as s3d

BRASS = ("brass", "#B88F38")
IRON = ("steel", "#2B2D30")
GLASS = ("glass", "#93B8C8")
STEEL = ("steel", "#34383E")


def build():
    parts = []
    # Curbed base (1200 x 1800 x 120)
    curb_outer = s3d.at(s3d.material(s3d.box("monitor_curb", 1200, 1800, 120), *IRON), z=0)
    curb_cut = s3d.at(s3d.box("curb_void", 1080, 1680, 120), z=0)
    parts.append(s3d.cut(curb_outer, curb_cut))

    # Four corner cast-iron posts (z=120..620)
    for sx in (-540, 540):
        for sy in (-840, 840):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 60, 60, 500), *IRON), x=sx, y=sy, z=120))

    # Pitched brass roof frame (z=620..780)
    roof_frame = s3d.at(s3d.material(s3d.box("monitor_roof_frame", 1200, 1800, 160), *BRASS), z=620)
    roof_cut = s3d.at(s3d.box("roof_frame_void", 1040, 1640, 160), z=620)
    parts.append(s3d.cut(roof_frame, roof_cut))

    # Translucent glass skylight panes (z=680..720)
    for sx in (-270, 270):
        parts.append(s3d.at(s3d.material(s3d.box(f"skylight_glass_{sx}", 460, 1640, 40), *GLASS), x=sx, z=680))

    # Brass ridge cap (z=780..840)
    parts.append(s3d.at(s3d.material(s3d.box("brass_ridge_cap", 120, 1800, 60), *BRASS), z=780))

    return s3d.assembly("roof_brs_skylight_monitor", *parts)
