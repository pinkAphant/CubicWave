"""Stylized low-poly graduation gear (commencement podium) seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#7E502C")
BRASS = ("brass", "#D4A83A")
DARK = ("painted_metal", "#22252A")
LAMP_LIGHT = ("light", "#FFE296")


def build():
    parts = []
    # Classic fluted oak lectern (920 x 720 x 1280)
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_plinth", 520, 60), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pedestal_column", 240, 960), *OAK), z=60))
        parts.append(s3d.at(s3d.material(s3d.cylinder("reading_desk", 620, 56), *OAK), z=1020, rx=10))
        parts.append(s3d.at(s3d.material(s3d.cylinder("seal_medallion", 180, 24), *BRASS), y=-128, z=620, rx=90))
        # Twin gooseneck mics + reading lamp
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"mic_stem_{sx}", 16, 220), *DARK), x=sx * 180, y=-120, z=1060, rx=-20))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"mic_head_{sx}", 44), *DARK), x=sx * 180, y=-190, z=1260))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lamp_arm", 20, 260), *BRASS), x=220, y=80, z=1060, rx=35))
        parts.append(s3d.at(s3d.material(s3d.cone("lamp_shade", 120, 80, d2=40), *LAMP_LIGHT), x=220, y=-60, z=1200))

    return s3d.assembly("ev_graduation_gear_commencement_podium", *parts)
