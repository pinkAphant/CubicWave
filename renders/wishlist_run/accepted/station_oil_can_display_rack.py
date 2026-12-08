"""station_oil_can_display_rack — 560x440x1360 mm vintage wire-frame motor-oil can display rack.

A-frame rack with top header plate holding twelve painted_metal (#e4b424) quart oil cans
(s3d.facets(10)).
"""
import sand3d as s3d

RED = ("painted_metal", "#c82824")
GOLD = ("painted_metal", "#e4b424")

W, D, H = 560, 440, 1360


def build():
    parts = []
    # A-frame side rails: two crossed pairs of legs
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"leg_f_{sx}", 30, 30, 1240), *RED),
                            x=sx * (W / 2 - 15), y=-D / 2 + 15, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"leg_b_{sx}", 30, 30, 1240), *RED),
                            x=sx * (W / 2 - 15), y=D / 2 - 15, z=0))
    # Crossed A-frame braces
    parts.append(s3d.at(s3d.material(s3d.box("brace_f", W - 60, 24, 24), *RED),
                        y=-D / 2 + 15, z=620))
    parts.append(s3d.at(s3d.material(s3d.box("brace_b", W - 60, 24, 24), *RED),
                        y=D / 2 - 15, z=620))
    # Three shelf tiers
    for i, z in enumerate((300, 620, 940)):
        parts.append(s3d.at(s3d.material(s3d.box(f"shelf_{i}", W - 60, D - 60, 20), *RED),
                            z=z))
    # Top header plate
    parts.append(s3d.at(s3d.material(s3d.box("header_plate", W, 24, 200), *RED),
                        y=D / 2 - 12, z=H - 200))
    # Twelve quart oil cans: 4 x 3 grid
    with s3d.facets(10):
        for i in range(4):
            for j in range(3):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"oil_can_{i}_{j}", 90, 150), *GOLD),
                                    x=-180 + i * 120, y=-120 + j * 120, z=960))
    return s3d.assembly("station_oil_can_display_rack", *parts)
