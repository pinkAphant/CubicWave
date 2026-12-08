"""Tiered walnut easel holding 12 fanned red hongbao envelopes with gold seals."""
import sand3d as s3d

WALNUT = ("walnut", "#4E2F1E")
RED = ("fabric", "#D92020")
GOLD = ("brass", "#E2B644")

ROWS = [
    (0, -80, 120),
    (1, 0, 220),
    (2, 80, 320),
]


def build():
    parts = []
    # Walnut stepped easel base (380 x 260 x 40)
    parts.append(s3d.at(s3d.material(s3d.box("easel_base", 380, 260, 40), *WALNUT), z=0))

    # Three stepped walnut tiers
    for idx, (ry, ty, tz) in enumerate(ROWS):
        parts.append(s3d.at(s3d.material(s3d.box(f"easel_tier_{idx}", 360, 70, 24), *WALNUT), y=ty, z=tz - 24))

    # 12 fanned red envelopes (4 per tier) with gold foil seals
    for idx, (ry, ty, tz) in enumerate(ROWS):
        for col in range(4):
            ex = -135 + col * 90
            parts.append(s3d.at(s3d.material(s3d.box(f"hongbao_{idx}_{col}", 76, 14, 110), *RED), x=ex, y=ty, z=tz, rx=ry))
            parts.append(s3d.at(s3d.material(s3d.box(f"seal_{idx}_{col}", 28, 10, 28), *GOLD), x=ex, y=ty - 8, z=tz + 45, rx=ry))

    return s3d.assembly("wf_lny_hongbao_envelope_stand", *parts)
