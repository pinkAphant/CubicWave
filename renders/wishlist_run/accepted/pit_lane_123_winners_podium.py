"""2440x960x920 mm 3-step race winner's podium seated at z=0."""
import sand3d as s3d

BLUE = ("painted_metal", "#2E5896")
CREAM = ("painted_metal", "#EAE8E0")
RED = ("fabric", "#C82824")


def build():
    parts = []
    # stepped 1st/2nd/3rd tiers (left to right: 2nd, 1st, 3rd)
    tiers = [(-800, 800, 400, 2), (0, 840, 920, 1), (800, 800, 300, 3)]
    for i, (cx, w, h, rank) in enumerate(tiers):
        block = s3d.at(s3d.material(s3d.box(f"podium_tier_{rank}", w, 960, h), *BLUE), x=cx, z=0)
        tread = s3d.at(s3d.material(s3d.box(f"podium_tread_{rank}", w - 40, 920, 20), *RED), x=cx, z=h)
        plaque = s3d.at(s3d.material(s3d.box(f"podium_plaque_{rank}", 220, 20, 140), *CREAM), x=cx, y=-480, z=h - 220)
        parts += [block, tread, plaque]
    return s3d.assembly("pit_lane_123_winners_podium", *parts)
