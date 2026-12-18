"""Fixed vinyl picture window (3-0/5-0), centered at X=0, Y=0, seated at Z=0.

Piece ID: `window_fixed_3050_vinyl`
Target bounding-box extents (sorted mm): 68 x 902 x 1511 mm (floor seated at z = 0)
Articulation: static rigid assembly
"""
import sand3d as s3d

VINYL = ("plastic", "#F3F3EF")
GLASS = ("glass", "#BFE3EE")


def build():
    frame = s3d.material(s3d.box("window_frame", 902, 68, 1511), *VINYL)
    s3d.at(frame, x=-451, y=-34, z=0, anchor="-X-Y-Z")

    sight = s3d.box("window_sight_cut", 826, 108, 1435)
    s3d.at(sight, x=-413, y=-54, z=38, anchor="-X-Y-Z")

    pocket = s3d.box("window_glass_pocket_cut", 850, 39, 1460)
    s3d.at(pocket, x=-425, y=-54, z=25, anchor="-X-Y-Z")
    frame = s3d.cut(frame, sight, pocket)

    # Inset IGU 4 mm behind exterior face (-30..-15) so exterior plane has zero coplanar Z-fight
    igu = s3d.material(s3d.box("window_igu", 850, 15, 1460), *GLASS, opacity=0.35)
    s3d.at(igu, x=-425, y=-30, z=25, anchor="-X-Y-Z")

    return s3d.assembly("window_fixed_3050_vinyl", frame, igu)
