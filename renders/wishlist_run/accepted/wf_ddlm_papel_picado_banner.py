"""Suspended papel picado paper banner with 8 alternating notched tissue flags."""
import sand3d as s3d

CORD = ("fabric", "#e8e0d0")
FLAG_COLORS = [
    ("fabric", "#e0287a"),
    ("fabric", "#f58a14"),
    ("fabric", "#229c8b"),
    ("fabric", "#6e2585"),
]

WIDTH = 2400
FLAG_W = 240
FLAG_H = 320
GAP = 60


def build():
    parts = []
    # Taut horizontal cord at z=400..420
    cord = s3d.at(
        s3d.material(s3d.box("papel_picado_cord", WIDTH, 12, 20), *CORD),
        y=0,
        z=400,
    )
    parts.append(cord)

    # 8 alternating notched tissue flags (240 x 40 x 320)
    for i in range(8):
        mat = FLAG_COLORS[i % len(FLAG_COLORS)]
        fx = -1020 + i * (FLAG_W + GAP)
        flag = s3d.at(
            s3d.material(s3d.box(f"papel_picado_flag_{i}", FLAG_W, 10, FLAG_H), *mat),
            x=fx,
            y=0,
            z=80,
        )
        parts.append(flag)

    return s3d.assembly("wf_ddlm_papel_picado_banner", *parts)
