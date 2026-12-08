"""Stylized low-poly rave totem: 12-petal glowing lotus sculpture with central stamen."""
import math
import sand3d as s3d

FABRIC = ("fabric", "#F4D8EC")
GLOW = ("light", "#FF68B8")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    parts = []
    with s3d.facets(12):
        base = s3d.at(s3d.material(s3d.cylinder("lotus_plinth", 620, 120), *STEEL), z=0)
        parts.append(base)
        # 12-petal lotus: outer ring of 6 + inner ring of 6, tilted outward
        for i in range(6):
            ang = i * 60
            r = 420
            px = int(r * math.cos(math.radians(ang)))
            py = int(r * math.sin(math.radians(ang)))
            petal = s3d.at(s3d.material(s3d.cylinder(f"outer_petal_{i}", 260, 520), *FABRIC),
                           x=px, y=py, z=120, rx=28, rz=ang)
            parts.append(petal)
        for i in range(6):
            ang = i * 60 + 30
            r = 220
            px = int(r * math.cos(math.radians(ang)))
            py = int(r * math.sin(math.radians(ang)))
            petal = s3d.at(s3d.material(s3d.cylinder(f"inner_petal_{i}", 220, 420), *FABRIC),
                           x=px, y=py, z=120, rx=18, rz=ang)
            parts.append(petal)
        stamen = s3d.at(s3d.material(s3d.cylinder("glowing_stamen", 300, 620), *GLOW), z=120)
        parts.append(stamen)
    return s3d.assembly("ev_rave_totem_glowing_lotus_prop", *parts)
