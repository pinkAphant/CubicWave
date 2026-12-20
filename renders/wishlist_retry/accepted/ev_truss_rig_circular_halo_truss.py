"""Stylized low-poly circular halo truss rig with 6 radial spotlights."""
import math
import sand3d as s3d

ALU = ("aluminium", "#C8D0D8")
BLACK = ("painted_metal", "#22252A")
LIGHT = ("light", "#FFE296")


def build():
    parts = []
    # Twin truss uprights at x=+-1100, y=0 (z=0..2950)
    for side, sx in [("left", -1100), ("right", 1100)]:
        base = s3d.at(s3d.material(s3d.box(f"upright_base_{side}", 200, 200, 40), *BLACK), x=sx, y=0, z=0)
        post = s3d.at(s3d.material(s3d.box(f"upright_post_{side}", 80, 80, 2870), *ALU), x=sx, y=0, z=40)
        parts.extend([base, post])

    # Horizontal circular truss ring (2200 mm dia, z=2750..2950)
    with s3d.facets(16):
        ring_outer = s3d.at(s3d.material(s3d.cylinder("halo_ring_outer", 2200, 200), *ALU), x=0, y=0, z=2750)
        ring_cut = s3d.at(s3d.cylinder("halo_ring_cut", 2000, 220), x=0, y=0, z=2740)
        ring = s3d.cut(ring_outer, ring_cut)
        parts.append(ring)

    # 6 radial spotlights suspended under the halo ring
    with s3d.facets(6):
        for i in range(6):
            ang = i * 60
            rad = math.radians(ang)
            px = int(round(1000 * math.cos(rad)))
            py = int(round(1000 * math.sin(rad)))
            spot = s3d.at(s3d.material(s3d.cylinder(f"halo_spot_{i}", 140, 180), *BLACK), x=px, y=py, z=2570)
            lens = s3d.at(s3d.material(s3d.cylinder(f"halo_lens_{i}", 120, 20), *LIGHT), x=px, y=py, z=2550)
            parts.extend([spot, lens])

    return s3d.assembly("ev_truss_rig_circular_halo_truss", *parts)
