"""Two-tier walnut wall record ledge displaying two upright LP jackets."""
import sand3d as s3d

WALNUT = ("walnut", "#6A482E")
LP_A = ("fabric", "#FFAA2B")
LP_B = ("fabric", "#38B6FF")


def build():
    parts = []
    # Lower shelf at z=0..24
    lower_shelf = s3d.at(s3d.material(s3d.box("ledge_lower_shelf", 640, 120, 24), *WALNUT), z=0)
    # Upper shelf at z=320..344
    upper_shelf = s3d.at(s3d.material(s3d.box("ledge_upper_shelf", 640, 120, 24), *WALNUT), z=320)
    # Back panel connecting shelves at z=24..320
    back_panel = s3d.at(s3d.material(s3d.box("ledge_back_panel", 640, 20, 296), *WALNUT), y=50, z=24)
    parts.extend([lower_shelf, upper_shelf, back_panel])

    # Two upright LP jackets resting on lower shelf (z=24..324)
    with s3d.facets(8):
        lp_a = s3d.at(s3d.material(s3d.box("retro_lp_jacket_a", 300, 16, 300), *LP_A), x=-160, y=-10, z=24)
        lp_b = s3d.at(s3d.material(s3d.box("retro_lp_jacket_b", 300, 16, 300), *LP_B), x=160, y=-10, z=24)
        parts.extend([lp_a, lp_b])

    return s3d.assembly("vinyl_display_shelf_wall", *parts)
