"""Oiled-paper wagasa parasol on weighted oak stand."""
import math
import sand3d as s3d

OAK = ("oak", "#5A3822")
BAMBOO = ("pine", "#C89B58")
CRIMSON = ("fabric", "#C92020")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("weighted_oak_stand", 320, 60), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stand_collar", 120, 40), *BRASS), z=60))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bamboo_pole", 44, 1950), *BAMBOO), z=100))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pole_cap", 64, 40), *BRASS), z=2050))

    # 24-rib crimson canopy built as 24 radial wedge facets
    canopy_z = 1780
    canopy_h = 320
    with s3d.facets(4):
        for i in range(24):
            ang = i * 15
            rad = ang * (math.pi / 180.0)
            # Wedge from center (r=0) to r=550
            pts = [(0, 0), (550, -145), (550, 145)]
            wedge = s3d.extrude(f"canopy_wedge_{i}", s3d.poly(pts), canopy_h)
            wedge = s3d.at(wedge, z=canopy_z, rz=ang)
            # Taper top slightly by shearing or just leave as faceted cone
            parts.append(s3d.material(wedge, *CRIMSON))

    return s3d.assembly("wf_jp_wagasa_umbrella_stand", *parts)
