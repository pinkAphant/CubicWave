"""Galvanized tubular bike-rack crowd barricade with 11 pickets and bridge feet."""
import sand3d as s3d

STEEL = ("steel", "#B8C0C8")
DARK = ("painted_metal", "#23282D")

W, D, H = 2200, 520, 1100


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"bridge_foot_{sx}", 44, 520), *STEEL), x=sx * 1078, y=260, z=22, rx=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"end_post_{sx}", 44, 1056), *STEEL), x=sx * 1078, z=22))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"side_hook_{sx}", 32, 120), *DARK), x=sx * 1078, y=20, z=900, rx=90))
        for rz in (220, 560, 1056):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"rail_{rz}", 40, 2156), *STEEL), x=-1078, z=rz, ry=90))
        for i in range(11):
            px = -900 + i * 180
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"picket_{i}", 24, 836), *STEEL), x=px, z=220))
    return s3d.assembly("ev_crowd_barricade_bike_rack_barricade", *parts)
