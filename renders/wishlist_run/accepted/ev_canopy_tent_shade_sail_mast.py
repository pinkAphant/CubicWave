"""Stylized low-poly canopy tent (shade sail mast) with 3 angled steel masts and hyperbolic fabric sail."""
import sand3d as s3d

STEEL = ("steel", "#454B52")
FABRIC = ("fabric", "#E88420")
CONCRETE = ("concrete", "#D4C9B8")

W, D, H = 2800, 2800, 2900


def build():
    parts = []
    # 3 angled steel perimeter masts (2 corners + 1 tall center mast)
    with s3d.facets(8):
        for name, mx, my, mh in [
            ("mast_front_left", -1280, -1280, 2100),
            ("mast_front_right", 1280, -1280, 2100),
            ("mast_back_center", 0, 1280, 2900),
        ]:
            parts.append(s3d.at(s3d.material(s3d.cylinder(name, 72, mh), *STEEL), x=mx, y=my, z=0))

    # Hyperbolic triangular shade sail canopy
    sail_pts = [
        (-1320, -1320, 2060),
        (1320, -1320, 2060),
        (0, 1320, 2860),
    ]
    sail = s3d.material(s3d.wire("shade_sail_fabric", sail_pts, 24), *FABRIC)
    parts.append(sail)

    # Concrete anchor pads under masts
    for name, mx, my in [
        ("pad_fl", -1280, -1280),
        ("pad_fr", 1280, -1280),
        ("pad_bc", 0, 1280),
    ]:
        parts.append(s3d.at(s3d.material(s3d.box(name, 220, 220, 40), *CONCRETE), x=mx, y=my, z=0))

    return s3d.assembly("ev_canopy_tent_shade_sail_mast", *parts)
