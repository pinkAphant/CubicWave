"""Stamped grey-steel spare wheel rim with dished face, 8 vent holes, and 5-bolt hub."""
import math
import sand3d as s3d

STEEL_GREY = ("painted_metal", "#565C64")
HUB_STEEL = ("brushed_steel", "#A6AEB6")

W, D, H = 420, 180, 420


def build():
    parts = []
    # Stepped outer rim barrel (d=420, depth=180, facets(14)) standing upright at z=0..420
    with s3d.facets(14):
        barrel = s3d.at(
            s3d.material(s3d.tube("wheel_rim_barrel", 420, 344, 180), *STEEL_GREY),
            x=0, y=90, z=210, rx=90, ry=6.43,
        )
        parts.append(barrel)

    # Dished central face pierced by 8 circular ventilation holes via s3d.hole()
    with s3d.facets(14):
        face = s3d.at(
            s3d.material(s3d.cylinder("wheel_dished_face", 356, 26), *STEEL_GREY),
            x=0, y=0, z=0,
        )
    with s3d.facets(6):
        for idx in range(8):
            ang = idx * 45
            rad = math.radians(ang)
            hx = round(118 * math.cos(rad))
            hy = round(118 * math.sin(rad))
            face = s3d.hole(face, 38, on=(hx, hy), depth=32)

    # Stand face upright at z=210, y=14 (inside barrel)
    face = s3d.at(face, x=0, y=14, z=210, rx=90)
    parts.append(face)

    # 5-bolt center hub ring
    with s3d.facets(10):
        hub_ring = s3d.at(
            s3d.material(s3d.cylinder("center_hub_ring", 110, 32), *HUB_STEEL),
            x=0, y=18, z=210, rx=90,
        )
        parts.append(hub_ring)

    with s3d.facets(6):
        for idx in range(5):
            ang = idx * 72
            rad = math.radians(ang)
            bx = round(38 * math.cos(rad))
            bz = 210 + round(38 * math.sin(rad))
            lug = s3d.at(
                s3d.material(s3d.cylinder(f"lug_bolt_{idx+1}", 14, 14), *STEEL_GREY),
                x=bx, y=-12, z=bz, rx=90,
            )
            parts.append(lug)

    return s3d.assembly("garage_wheel_rim_steel", *parts)
