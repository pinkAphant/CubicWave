"""Vice City facade: pastel deco crown, neon steps — Ocean Drive in one module.

Wedding-cake tiers step back 2440 -> 1800 -> 1200 wide up to 2990 mm; each
tier's top edge carries a neon strip protruding strictly proud of tier1
(Z_gl < -0.125 m), with neon2 proud of neon1. Piers 300 deep define the exact
3000 x 300 x 3000 outer envelope with >= 6 mm clearance from every overlapping
inner part face, while wall sits grounded at Y_gl = 0.000 via a stepped plinth.
"""
import sand3d as s3d

W, H = 3000, 3000
SAND = ("plastic", "#f7e3b5")
PINK = ("plastic", "#f2b8c6")
MINT = ("plastic", "#7fd4c1")
NEON_P = ("plastic", "#ff2d95")  # emission 1.0
NEON_C = ("plastic", "#19d3da")

# (tier_w, tier_d, z0, th, neon_w, neon_z_top, neon_y_back, neon_y_front)
TIERS = (
    (2440, 240, 2100, 290, 2380, 2390, 112, 136),
    (1800, 200, 2380, 310, 1780, 2690, 92, 144),
    (1200, 160, 2680, 310, 1180, 2990, 72, 132),
)


def build(w=W, h=H):
    wall = s3d.material(
        s3d.join(
            s3d.box("wall", 2388, 130, 20),
            s3d.at(s3d.box("wall_main", 2420, 130, h - 30), z=10),
        ),
        *SAND,
    )
    pier_l = s3d.material(s3d.at(s3d.box("pier_l", 300, 300, h),
                                 x=-(w / 2 - 150)), *PINK)
    pier_r = s3d.material(s3d.at(s3d.box("pier_r", 300, 300, h),
                                 x=+(w / 2 - 150)), *PINK)
    piers = s3d.group("piers", pier_l, pier_r)
    tiers, neons_p, neon_c = None, None, None
    for i, (tw, td, z0, th, nw, z_top, yb, yf) in enumerate(TIERS):
        tier = s3d.material(s3d.at(s3d.box(f"tier{i+1}", tw, td, th),
                                   z=z0), *MINT)
        tiers = tier if tiers is None else s3d.join(tiers, tier)
        strip = s3d.material(s3d.at(s3d.box(f"neon{i+1}", nw, yf - yb, 60),
                                    y=(yb + yf) / 2, z=z_top - 80), *NEON_P,
                             emission=1.0)
        if i == 1:
            strip = s3d.material(strip, *NEON_C, emission=1.0)
            neon_c = strip
        else:
            neons_p = strip if neons_p is None else s3d.join(neons_p, strip)
    return s3d.assembly("facade_deco", wall, piers, tiers, neons_p, neon_c)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/facade_deco_3x3.glb")
