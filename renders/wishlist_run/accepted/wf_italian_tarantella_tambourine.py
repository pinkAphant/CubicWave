"""Ribboned Italian tarantella tambourine on easel with 8 jingle pairs."""
import sand3d as s3d

OAK = ("oak", "#7A4C2A")
BRASS = ("brass", "#D6A84A")
CRIMSON = ("fabric", "#B81D24")
VELVET = ("velvet", "#6B1218")

WIDTH = 360
DEPTH = 120
HEIGHT = 380


def build():
    parts = []
    # Easel base seated at z=0
    easel_base = s3d.at(s3d.material(s3d.box("tambourine_easel_base", 180, 120, 24), *OAK), z=0)
    easel_stem = s3d.at(s3d.material(s3d.box("tambourine_easel_stem", 36, 36, 120), *OAK), z=24)
    parts.extend([easel_base, easel_stem])

    with s3d.facets(12):
        # Steam-bent oak hoop (360 mm dia, 24 mm thick)
        hoop = s3d.at(
            s3d.material(s3d.tube("tambourine_oak_hoop", 360, 312, 24), *OAK),
            z=HEIGHT - 180,
            rx=90,
        )
        parts.append(hoop)

        # 8 brass jingle pairs around hoop
        for i in range(8):
            import math
            ang = math.radians(i * 45)
            jx = int(round(168 * math.cos(ang)))
            jz = HEIGHT - 180 + int(round(168 * math.sin(ang)))
            jingle = s3d.at(
                s3d.material(s3d.box(f"tambourine_jingle_{i}", 24, 24, 24), *BRASS),
                x=jx,
                y=-12,
                z=jz - 12,
            )
            parts.append(jingle)

    # Trailing crimson ribbons
    for i, rx in enumerate([-110, 0, 110]):
        ribbon = s3d.at(
            s3d.material(s3d.box(f"tambourine_ribbon_{i}", 24, 12, 140), *CRIMSON),
            x=rx,
            y=-18,
            z=100,
        )
        parts.append(ribbon)

    return s3d.assembly("wf_italian_tarantella_tambourine", *parts)
