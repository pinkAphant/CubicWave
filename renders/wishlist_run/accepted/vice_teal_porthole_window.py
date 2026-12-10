"""Vice City C12 electric teal and chrome Art Deco circular porthole window."""
import sand3d as s3d

TEAL = ("painted_metal", "#00A896")
CHROME = ("chrome", "#D0D6DC")
GLASS = ("glass", "#B8E4EC")


def build():
    parts = []
    # Lower sill seated at z=0 (1100 x 300 x 120)
    sill = s3d.at(s3d.material(s3d.box("porthole_sill", 1100, 300, 120), *CHROME), z=0)
    parts.append(sill)

    with s3d.facets(8):
        # Outer teal circular porthole frame (d=880, outer d=1000 -> 1100 wide)
        outer_ring = s3d.at(
            s3d.material(s3d.tube("porthole_outer_ring", 1000, 880, 180), *TEAL),
            y=90, z=550, rx=90,
        )
        # Inner chrome mullion ring
        inner_ring = s3d.at(
            s3d.material(s3d.tube("porthole_inner_ring", 420, 360, 120), *CHROME),
            y=60, z=550, rx=90,
        )
        # Glass pane
        pane = s3d.at(
            s3d.material(s3d.cylinder("porthole_glass_pane", 880, 24), *GLASS),
            y=12, z=550, rx=90,
        )
        parts.extend([outer_ring, inner_ring, pane])

    # Radiating chrome mullions connecting inner ring to outer ring
    for idx, (mx, mz) in enumerate([(0, 210), (0, 890), (-210, 550), (210, 550), (-150, 310), (150, 310), (-150, 790), (150, 790)]):
        mull = s3d.at(
            s3d.material(s3d.box(f"porthole_mullion_{idx}", 36, 40, 220), *CHROME),
            x=mx, y=0, z=mz - 110,
        )
        parts.append(mull)

    return s3d.assembly("vice_teal_porthole_window", *parts)
