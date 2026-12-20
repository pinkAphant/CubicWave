"""360x120x380 mm ribboned folk tambourine on easel seated at z=0: oak steam-bent hoop
with 8 brass jingle pairs and trailing crimson ribbons."""
import math
import sand3d as s3d

OAK = ("oak", "#7A4C2A")
BRASS = ("brass", "#D6A84A")
CRIMSON = ("fabric", "#B81E2E")


def build():
    parts = []
    with s3d.facets(12):
        hoop = s3d.at(s3d.material(s3d.torus("tambourine_hoop", 320, 26), *OAK),
                      z=200, rx=90)
        parts.append(hoop)
        for i in range(8):
            a = math.radians(i * 45)
            x = int(round(160 * math.cos(a)))
            z = 200 + int(round(160 * math.sin(a)))
            parts.append(s3d.at(s3d.material(s3d.box(f"jingle_pair_{i}", 26, 14, 26), *BRASS),
                                x=x, y=0, z=z - 13))
    for i, rx in enumerate((-22, 0, 22)):
        parts.append(s3d.at(s3d.material(s3d.box(f"crimson_ribbon_{i}", 22, 10, 200), *CRIMSON),
                            x=rx, y=-20, z=0, rx=rx))
    return s3d.assembly("wf_italian_tarantella_tambourine", *parts)
