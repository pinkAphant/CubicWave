"""ss_ceiling_tri — C12 equilateral station ceiling slab: 3000 x 2598.076 x 200.

Three poly-extruded trapezoid strips (z 0..192) ring a triangular centre hole
1400 across; the teal diffuser prism (z 8..200, side 1390 — inset ~3 mm per
edge) fills the hole recessed 8 mm at the soffit; three chalk corner tabs seat
on the strip field flush with the 200 datum (z 192..200). No booleans.
"""
import math

import sand3d as s3d

SIDE, T = 3000, 200
H = 1500 * math.sqrt(3)
CX, CY = 0.0, -H / 6               # the triangle's centre
HOLE, DIFF = 1400.0, 1390.0        # hole and diffuser side lengths, same centroid
CHALK = ("painted_metal", "#DCE2DD")
TEAL_LIGHT = ("light", "#9ff5ea")

PIECE_META = {"no_collider": ["ceiling_diffuser"]}


def _similar(side):
    """The outer triangle shrunk about its centre to `side` across."""
    s = side / SIDE
    return [(CX + s * (x - CX), CY + s * (y - CY))
            for x, y in ((-SIDE / 2, -H / 2), (SIDE / 2, -H / 2), (0, H / 2))]


def build():
    a = (-SIDE / 2, -H / 2)
    b = (SIDE / 2, -H / 2)
    c = (0.0, H / 2)
    ha, hb, hc = _similar(HOLE)

    strips = [
        s3d.material(s3d.extrude(name, s3d.poly([o1, o2, i1, i2]), 192), *CHALK, roughness=0.9)
        for name, (o1, o2), (i1, i2) in (
            ("ceiling_ring_a", (a, b), (hb, ha)),
            ("ceiling_ring_b", (b, c), (hc, hb)),
            ("ceiling_ring_c", (c, a), (ha, hc)),
        )
    ]

    diffuser = s3d.material(
        s3d.at(s3d.extrude("ceiling_diffuser", s3d.poly(_similar(DIFF)), 192), z=8),
        *TEAL_LIGHT, emission=0.8)

    tabs = [s3d.material(
        s3d.at(s3d.box(f"ceiling_tab_{chr(97 + i)}", 120, 120, 8), x=cx, y=cy, z=192),
        *CHALK, roughness=0.9)
        for i, (cx, cy) in enumerate(((-1275, -1169), (1275, -1169), (0, 1040)))]

    return s3d.assembly("ss_ceiling_tri", *strips, diffuser, *tabs)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_ceiling_tri_3m.glb")
