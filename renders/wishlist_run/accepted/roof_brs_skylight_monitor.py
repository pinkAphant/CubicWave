"""Aged brass and cast iron pitched glass-and-frame rooftop skylight monitor."""
import sand3d as s3d

BRASS = ("brass", "#B88F38")
IRON = ("steel", "#2B2D30")
GLASS = ("glass", "#88C4DC")


def build():
    parts = []
    # Curbed base (1200 x 1800 x 120)
    curb = s3d.at(s3d.material(s3d.box("monitor_curb", 1200, 1800, 120), *IRON), z=0)
    parts.append(curb)

    # Pitched brass monitor frame (z=120..620)
    for sx in (-580, 580):
        side = s3d.at(s3d.material(s3d.box(f"monitor_side_{sx}", 40, 1760, 500), *BRASS), x=sx, z=120)
        parts.append(side)
    for sy in (-880, 880):
        end = s3d.at(s3d.material(s3d.box(f"monitor_end_{sy}", 1120, 40, 500), *BRASS), y=sy, z=120)
        parts.append(end)

    # Pitched glass roof panes (z=620..750)
    pane_l = s3d.at(s3d.material(s3d.box("glass_pane_l", 360, 1720, 130), *GLASS), x=-185, z=620)
    pane_r = s3d.at(s3d.material(s3d.box("glass_pane_r", 360, 1720, 130), *GLASS), x=185, z=620)
    ridge = s3d.at(s3d.material(s3d.box("glass_ridge", 60, 1740, 130), *BRASS), z=620)
    parts.extend([pane_l, pane_r, ridge])

    return s3d.assembly("roof_brs_skylight_monitor", *parts)
