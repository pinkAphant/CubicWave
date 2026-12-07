"""C12 3000x3000x200 mm poured basement floor slab seated at z=0: main trowel-finished `concrete` (#8d8c87) slab 200 mm thick with 16 mm perimeter chamfer, two orthogonal 20x12 mm control-joint grooves cut at x=0 and y=0, and a 40x25 mm French-drain relief channel along the -Y edge. Flush C12 square edge sockets."""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
CONCRETE = ("concrete", "#8d8c87")
C12 = ("concrete", "#8f9297")

PIECE_META = {"no_collider": ["foundation_relief"]}


def build():
    slab = s3d.material(s3d.chamfer(s3d.box("foundation_slab", 3000, 3000, 200), 16), *CONCRETE)
    s3d.hole(slab, 20, on=(0, 0), depth=12)
    s3d.hole(slab, 20, on=(0, 0), depth=12, rx=90)
    drain = s3d.material(
        s3d.at(s3d.box("foundation_relief", 40, 25, 18), x=0, y=-1475, z=182),
        *CHALK,
    )
    sockets = [
        s3d.material(
            s3d.at(s3d.box(f"foundation_socket_{side}_{sign}", 120, 120, 120), x=cx, y=cy, z=0),
            *C12,
        )
        for side, cx in (("east", 1380), ("west", -1380))
        for sign, cy in (("north", 1380), ("south", -1380))
    ]
    return s3d.assembly("c12_rambler_bsmt_slab_3x3", slab, drain, *sockets)
