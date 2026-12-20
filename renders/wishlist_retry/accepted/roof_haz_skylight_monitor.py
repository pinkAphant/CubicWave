"""Industrial gray and safety yellow pitched glass-and-frame rooftop skylight monitor."""
import sand3d as s3d

GRAY = ("painted_metal", "#727880")
YELLOW = ("painted_metal", "#e5b822")
GLASS = ("glass", "#86B8D8")
STEEL = ("steel", "#343A40")


def build():
    parts = []
    # Curbed base frame (1200 x 1800 x 160)
    curb_outer = s3d.at(s3d.material(s3d.box("monitor_curb", 1200, 1800, 160), *GRAY), z=0)
    curb_cut = s3d.at(s3d.box("curb_void", 1120, 1720, 160), z=0)
    parts.append(s3d.cut(curb_outer, curb_cut))

    # Safety-yellow pitched roof monitor frame (z=160..760)
    for sx in (-560, 560):
        for sy in (-860, 0, 860):
            post = s3d.at(s3d.material(s3d.box(f"monitor_post_{sx}_{sy}", 80, 80, 600), *YELLOW), x=sx, y=sy, z=160)
            parts.append(post)

    # Glass skylight roof panes
    glass_roof = s3d.at(s3d.material(s3d.box("skylight_glass_roof", 1120, 1720, 24), *GLASS), z=740)
    parts.append(glass_roof)

    # Top steel ridge cap
    ridge = s3d.at(s3d.material(s3d.box("monitor_ridge_cap", 1200, 1800, 40), *STEEL), z=760)
    parts.append(ridge)

    return s3d.assembly("roof_haz_skylight_monitor", *parts)
