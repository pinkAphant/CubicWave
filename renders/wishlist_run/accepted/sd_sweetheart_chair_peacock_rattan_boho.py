"""Boho rattan peacock wedding chair seated at z=0 (920x680x1420 mm).

Hourglass woven oak base, circular seat with fabric cushion, and a tall fanned
openwork pine backrest.
"""
import sand3d as s3d

OAK = ("oak", "#C29658")
FABRIC = ("fabric", "#F4F0E8")
PINE = ("pine", "#CEA464")


def build():
    parts = []
    with s3d.facets(12):
        # hourglass woven base: bottom disc, narrow waist, top seat disc
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_foot_disc", 560, 40), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_waist", 240, 320), *OAK), z=40))
        parts.append(s3d.at(s3d.material(s3d.cylinder("seat_disc", 620, 40), *OAK), z=360))
        parts.append(s3d.at(s3d.material(s3d.cylinder("seat_cushion", 560, 90), *FABRIC), z=400))
        # tall fanned openwork backrest: 7 radiating pine slats
        for i in range(7):
            a = -60 + i * 20
            parts.append(s3d.at(s3d.material(s3d.box(f"back_slat_{i}", 40, 40, 900), *PINE),
                                x=0, y=250, z=440, ry=a))
    return s3d.assembly("sd_sweetheart_chair_peacock_rattan_boho", *parts)
