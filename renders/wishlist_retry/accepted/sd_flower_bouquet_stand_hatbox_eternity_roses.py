"""Luxury round hatbox of eternity roses with brass ribbon and 16 crimson roses."""
import math
import sand3d as s3d

VELVET = ("velvet", "#1E2024")
BRASS = ("brass", "#D4A23E")
CRIMSON = ("fabric", "#C81E38")


def build():
    parts = []
    with s3d.facets(12):
        body = s3d.at(s3d.material(s3d.cylinder("hatbox_body", 260, 180), *VELVET), z=0)
        lid = s3d.at(s3d.material(s3d.cylinder("hatbox_lid", 260, 52), *VELVET), z=180)
        parts.extend([body, lid])
        ribbon = s3d.at(s3d.material(s3d.cylinder("brass_ribbon_band", 264, 24), *BRASS), z=168)
        parts.append(ribbon)

    with s3d.facets(4):
        for i in range(16):
            ang = i * (2 * math.pi / 16)
            rx = int(round(86 * math.cos(ang)))
            ry = int(round(86 * math.sin(ang)))
            rose = s3d.at(s3d.material(s3d.sphere(f"crimson_rose_{i}", 44), *CRIMSON), x=rx, y=ry, z=232)
            parts.append(rose)

    return s3d.assembly("sd_flower_bouquet_stand_hatbox_eternity_roses", *parts)
