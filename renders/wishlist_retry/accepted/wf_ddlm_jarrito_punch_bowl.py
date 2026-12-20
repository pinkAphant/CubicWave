"""Terracotta clay punch bowl surrounded by six loop-handled jarrito mugs."""
import sand3d as s3d

CERAMIC = ("ceramic", "#9E4A28")
CREAM = ("ceramic", "#E8DCC8")


def build():
    parts = []
    with s3d.facets(12):
        bowl_profile = s3d.poly([
            (0, 0), (110, 0), (180, 120), (220, 220),
            (200, 220), (160, 130), (0, 20),
        ])
        bowl = s3d.at(s3d.material(s3d.revolve("punch_bowl", bowl_profile), *CERAMIC), z=0)
        parts.append(bowl)

        for i in range(6):
            ang = i * 60
            mx = int(round(175 * __import__("math").cos(__import__("math").radians(ang))))
            my = int(round(175 * __import__("math").sin(__import__("math").radians(ang))))
            mug = s3d.at(s3d.material(s3d.cylinder(f"jarrito_mug_{i}", 76, 96), *CERAMIC), x=mx, y=my, z=0)
            parts.append(mug)
            hx = int(round(222 * __import__("math").cos(__import__("math").radians(ang))))
            hy = int(round(222 * __import__("math").sin(__import__("math").radians(ang))))
            handle = s3d.at(s3d.material(s3d.box(f"jarrito_handle_{i}", 24, 16, 56), *CREAM), x=hx, y=hy, z=24)
            parts.append(handle)

    return s3d.assembly("wf_ddlm_jarrito_punch_bowl", *parts)
