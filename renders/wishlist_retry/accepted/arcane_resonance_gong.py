"""Arcane Resonance Temple Gong with carved walnut torii frame and glowing rune center."""
import sand3d as s3d

WALNUT = ("walnut", "#52321E")
BRASS = ("brass", "#E2B44C")
GLOW = ("light", "#58C8FF")


def build():
    parts = []
    # Carved walnut torii-style frame (1120 x 520 x 1620)
    for side, sx in [("left", -480), ("right", 480)]:
        base = s3d.at(s3d.box(f"frame_base_{side}", 160, 520, 80), x=sx, z=0)
        post = s3d.at(s3d.box(f"frame_post_{side}", 120, 120, 1420), x=sx, z=80)
        parts.extend([s3d.material(base, *WALNUT), s3d.material(post, *WALNUT)])

    crossbar = s3d.at(s3d.box("frame_crossbar", 1120, 120, 100), z=1420)
    top_beam = s3d.at(s3d.box("frame_top_beam", 1120, 160, 100), z=1520)
    parts.extend([s3d.material(crossbar, *WALNUT), s3d.material(top_beam, *WALNUT)])

    # Suspended hammered brass rune-etched gong (d=860, t=44)
    with s3d.facets(12):
        gong = s3d.at(s3d.cylinder("brass_gong", 860, 44), y=22, z=840, rx=90)
        parts.append(s3d.material(gong, *BRASS))

        # Glowing arcane center boss + rune ring
        boss = s3d.at(s3d.sphere("arcane_gong_boss", 180), y=-24, z=750)
        rune_ring = s3d.at(s3d.torus("arcane_rune_ring", 480, 24), y=-20, z=600, rx=90)
        parts.extend([s3d.material(boss, *GLOW), s3d.material(rune_ring, *GLOW)])

    # Twin suspension cords connecting crossbar to gong
    for side, sx in [("left", -220), ("right", 220)]:
        cord = s3d.at(s3d.box(f"suspension_cord_{side}", 24, 24, 120), x=sx, z=1300)
        parts.append(s3d.material(cord, *WALNUT))

    return s3d.assembly("arcane_resonance_gong", *parts)
