"""Arcane Resonance Temple Gong with carved walnut torii frame and hammered brass disc."""
import sand3d as s3d

WALNUT = ("walnut", "#52321E")
BRASS = ("brass", "#E2B44C")
GLOW = ("light", "#58C8FF")


def build():
    parts = []
    # Carved walnut torii-style frame (1120 x 520 x 1620)
    for side, sx in [("left", -480), ("right", 480)]:
        base = s3d.at(s3d.box(f"frame_base_{side}", 160, 520, 80), x=sx, z=0)
        post = s3d.at(s3d.box(f"frame_post_{side}", 110, 110, 1420), x=sx, z=80)
        parts.extend([s3d.material(base, *WALNUT), s3d.material(post, *WALNUT)])

    cross_beam = s3d.at(s3d.box("frame_cross_beam", 1120, 120, 100), z=1420)
    top_beam = s3d.at(s3d.box("frame_top_beam", 1040, 140, 80), z=1540)
    parts.extend([s3d.material(cross_beam, *WALNUT), s3d.material(top_beam, *WALNUT)])

    # Suspended hammered brass rune-etched gong (d=760, t=48)
    with s3d.facets(12):
        gong = s3d.at(s3d.cylinder("brass_gong_disc", 760, 48), y=24, z=820, rx=90)
        boss = s3d.at(s3d.sphere("gong_center_boss", 180), y=-24, z=820)
        parts.extend([s3d.material(gong, *BRASS), s3d.material(boss, *GLOW)])

    # Suspension cords connecting cross_beam to gong
    for side, sx in [("left", -220), ("right", 220)]:
        cord = s3d.at(s3d.box(f"suspension_cord_{side}", 24, 24, 220), x=sx, y=0, z=1220)
        parts.append(s3d.material(cord, *WALNUT))

    return s3d.assembly("arcane_resonance_gong", *parts)
