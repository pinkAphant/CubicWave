"""ev_stage_deck_makeup_vanity_station — 1250x680x1680 mm stylized low-poly stage deck.

Folding `painted_metal` (#1e2024) dressing-room road case opened to reveal a `glass`
(#b8d8e8) mirror ringed by 10 `light` (#fff2d0) vanity bulbs.
"""
import sand3d as s3d

CASE = ("painted_metal", "#1E2024")
TRIM = ("painted_metal", "#C8CDD4")
MIRROR = ("glass", "#B8D8E8")
BULB = ("light", "#FFF2D0")
VELVET = ("velvet", "#7A1F2B")

W, D, H = 1250, 680, 1680


def build():
    parts = []
    # road-case base with recessed interior cavity
    base = s3d.at(s3d.box("vanity_case_base", W, D, 420), z=0)
    cavity = s3d.at(s3d.box("vanity_case_cavity", W - 80, D - 80, 340), z=120)
    base = s3d.cut(base, cavity)
    parts.append(s3d.material(base, *CASE))
    # recessed velvet seat pad inside the cavity
    pad = s3d.at(s3d.box("vanity_velvet_pad", W - 120, D - 120, 60), z=120)
    parts.append(s3d.material(pad, *VELVET))
    # chrome corner trim posts
    for sx in (-1, 1):
        for sy in (-1, 1):
            post = s3d.at(s3d.box(f"case_trim_post_{sx}_{sy}", 40, 40, 420),
                          x=sx * (W / 2 - 20), y=sy * (D / 2 - 20), z=0)
            parts.append(s3d.material(post, *TRIM))
    # mirror frame standing on the case lid
    frame = s3d.at(s3d.box("mirror_frame", 760, 60, 1260), y=120, z=420)
    parts.append(s3d.material(frame, *CASE))
    mirror = s3d.at(s3d.box("vanity_mirror", 640, 20, 1140), y=86, z=480)
    parts.append(s3d.material(mirror, *MIRROR))
    # 10 vanity bulbs: 4 left, 4 right, 2 top
    with s3d.facets(8):
        for i in range(4):
            b = s3d.at(s3d.sphere(f"vanity_bulb_l_{i}", 70),
                       x=-420, y=80, z=560 + i * 300)
            parts.append(s3d.material(b, *BULB))
            b = s3d.at(s3d.sphere(f"vanity_bulb_r_{i}", 70),
                       x=420, y=80, z=560 + i * 300)
            parts.append(s3d.material(b, *BULB))
        for sx in (-1, 1):
            b = s3d.at(s3d.sphere(f"vanity_bulb_top_{sx}", 70),
                       x=sx * 200, y=80, z=1610)
            parts.append(s3d.material(b, *BULB))
    return s3d.assembly("ev_stage_deck_makeup_vanity_station", *parts)
