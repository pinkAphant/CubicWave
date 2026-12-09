"""Wooden-framed peacock rangoli tray seated at z=0."""
import math
import sand3d as s3d

WALNUT = ("walnut", "#4E2F1D")
COBALT = ("painted_metal", "#1E40AF")
EMERALD = ("painted_metal", "#047857")
SAFFRON = ("painted_metal", "#F59E0B")


def build():
    parts = []
    with s3d.facets(8):
        rim = s3d.at(s3d.tube("octagonal_walnut_rim", 1100, 980, 28), z=0)
        parts.append(s3d.material(rim, *WALNUT))
        for i in range(8):
            deg = i * 45
            rad = math.radians(deg)
            seg = s3d.at(s3d.box(f"powder_segment_{i}", 220, 120, 12), x=math.cos(rad) * 320, y=math.sin(rad) * 320, z=8, rz=deg)
            mat = COBALT if i % 2 == 0 else (EMERALD if i % 3 == 0 else SAFFRON)
            parts.append(s3d.material(seg, *mat))
        center = s3d.at(s3d.cylinder("saffron_center", 260, 16), z=8)
        parts.append(s3d.material(center, *SAFFRON))
    return s3d.assembly("wf_diwali_rangoli_peacock_frame", *parts)
