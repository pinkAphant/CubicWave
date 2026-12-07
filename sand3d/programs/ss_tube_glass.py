"""ss_tube_glass — 3000 x 800 x 800 clear corridor tube along X, floor-seated.

Glass octagon OD 760, axis z=+400 (y/z +/-380 about it, opacity 0.28, no
collider). Three teal OD 800 x 40 brace rings at x=-1000/0/+1000 and slate
OD 800 x 100 end collars at x in [-1500,-1400] / [1400,1500] — the OD 800
hardware defines the exact 800 mm envelope (authored y in [-400, 400],
z in [0, 800]). Box colliders on rings + collars only; the glass carries none.
"""
import sand3d as s3d

GLASS = ("glass", "#cfe8ff")
TEAL = ("painted_metal", "#16A89B")
SLATE = ("painted_metal", "#23282D")

PIECE_META = {"no_collider": ["tube_glass"]}


def build():
    tube_glass = s3d.material(
        s3d.sweep("tube_glass", s3d.polygon(8, 760), [(-1500, 0, 400), (1500, 0, 400)]),
        *GLASS, opacity=0.28,
    )

    tube_rings = s3d.material(
        s3d.sweep("tube_rings", s3d.polygon(8, 800), [(-1020, 0, 400), (-980, 0, 400)]),
        *TEAL,
    )
    tube_rings = s3d.join(
        tube_rings,
        s3d.material(
            s3d.sweep("tube_ring_mid", s3d.polygon(8, 800), [(-20, 0, 400), (20, 0, 400)]),
            *TEAL,
        ),
        s3d.material(
            s3d.sweep("tube_ring_hi", s3d.polygon(8, 800), [(980, 0, 400), (1020, 0, 400)]),
            *TEAL,
        ),
    )

    tube_collars = s3d.material(
        s3d.sweep("tube_collars", s3d.polygon(8, 800), [(-1500, 0, 400), (-1400, 0, 400)]),
        *SLATE,
    )
    tube_collars = s3d.join(
        tube_collars,
        s3d.material(
            s3d.sweep("tube_collar_hi", s3d.polygon(8, 800), [(1400, 0, 400), (1500, 0, 400)]),
            *SLATE,
        ),
    )

    return s3d.assembly("ss_tube_glass", tube_glass, tube_rings, tube_collars)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_tube_glass_3m.glb")
