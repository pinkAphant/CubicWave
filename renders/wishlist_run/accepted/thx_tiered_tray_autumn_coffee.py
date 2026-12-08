"""Two-tier galvanized autumn cocoa and spice tray with pumpkin mug, syrup, and rolling pin."""
import sand3d as s3d

STEEL = ("brushed_steel", "#9EA5AC")
PUMPKIN = ("ceramic", "#EA580C")
SYRUP = ("glass", "#7C2D12")
WALNUT = ("walnut", "#5B3622")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("lower_tray", 310, 14), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.tube("lower_rim", 310, 290, 22), *STEEL), z=14))
        parts.append(s3d.at(s3d.material(s3d.cylinder("upper_tray", 220, 12), *STEEL), z=190))
        parts.append(s3d.at(s3d.material(s3d.tube("upper_rim", 220, 200, 20), *STEEL), z=202))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_post", 24, 176), *STEEL), z=14))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mug_body", 86, 96), *PUMPKIN), x=-52, y=-30, z=202))
        parts.append(s3d.at(s3d.material(s3d.torus("mug_handle", 54, 12), *PUMPKIN), x=-102, y=-30, z=250, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("syrup_bottle", 62, 145), *SYRUP), x=52, y=30, z=202))
        parts.append(s3d.at(s3d.material(s3d.cone("syrup_neck", 62, 32, d2=28), *SYRUP), x=52, y=30, z=347))
        parts.append(s3d.at(s3d.material(s3d.cylinder("rolling_pin", 38, 150), *WALNUT), x=-60, y=65, z=221, ry=90))
        parts.append(s3d.at(s3d.material(s3d.sphere("handle_bead", 34), *WALNUT), y=-137, z=190))
    return s3d.assembly("thx_tiered_tray_autumn_coffee", *parts)
