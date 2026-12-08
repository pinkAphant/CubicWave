"""Colorful 6-arm festival directional wayfinder post."""
import sand3d as s3d

OAK = ("oak", "#7A4E2D")
SKY = ("painted_metal", "#38BDF8")
YELLOW = ("painted_metal", "#FACC15")
PINK = ("painted_metal", "#EC4899")
GREEN = ("painted_metal", "#4ADE80")
LANTERN = ("light", "#EC4899")

WIDTH = 640
DEPTH = 640
HEIGHT = 2800


def build():
    parts = []
    with s3d.facets(8):
        base = s3d.at(s3d.cylinder("totem_base", 420, 120), z=0)
        pole = s3d.at(s3d.cylinder("oak_totem_pole", 180, 2480), z=120)
        parts.extend([s3d.material(base, *OAK), s3d.material(pole, *OAK)])

    # 6 staggered arrow signs (z = 600..1900)
    sign_specs = [
        (600, 1, SKY),
        (860, -1, YELLOW),
        (1120, 1, PINK),
        (1380, -1, GREEN),
        (1640, 1, SKY),
        (1900, -1, YELLOW),
    ]
    for idx, (sz, sx, mat) in enumerate(sign_specs):
        arm = s3d.at(s3d.box(f"sign_arm_{idx}", 260, 44, 44), x=sx * 180, z=sz)
        blade = s3d.at(s3d.box(f"sign_blade_{idx}", 320, 36, 140), x=sx * 320, z=sz - 48)
        parts.extend([s3d.material(arm, *OAK), s3d.material(blade, *mat)])

    with s3d.facets(8):
        cap = s3d.at(s3d.cone("lantern_cap", 260, 120, d2=80), z=2600)
        lantern = s3d.at(s3d.sphere("festival_lantern", 200), z=2600)
        parts.extend([s3d.material(cap, *OAK), s3d.material(lantern, *LANTERN)])

    return s3d.assembly("fest_festival_wayfinder_totem", *parts)
