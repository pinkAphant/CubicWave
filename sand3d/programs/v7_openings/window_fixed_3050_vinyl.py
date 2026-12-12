"""Fixed vinyl picture window, call-out 3-0/5-0, 2-11/16 in frame, 3/4 in insulating glass.

Piece ID: `window_fixed_3050_vinyl`
Target bounding-box extents (sorted mm): 68 x 902 x 1511 mm (floor seated at z = 0)
Articulation: static rigid assembly

Sizes (Pella Encompass FixedFrame design data and Pella vinyl overview):
  nominal 36 x 60 in = rough opening; frame = nominal - 1/2 in -> 35-1/2 x 59-1/2 in -> 902 x 1511
  frame depth 2-11/16 in -> 68 (the only depth Pella lists at 3-0 width)
  visible glass = frame - 3 in -> 32-1/2 x 56-1/2 in -> 826 x 1435 (38 mm sightline all round)
  actual glass = frame - 2 in -> 33-1/2 x 57-1/2 in -> 850.9 x 1460.5; used 850 x 1460 (26 mm bite at the sides and top, 25 at the bottom)
  insulating glass unit 3/4 in overall -> 19, glazed from the exterior face (front, -Y)
The IGU is one 19 mm glass part: its two 3 mm panes are thinner than the 10 mm floor sand3d training uses.
"""
import sand3d as s3d

VINYL = ('plastic', '#f3f3ef')
GLASS = ('glass', '#bfe3ee')


def build():
    frame = s3d.material(s3d.box('window_frame', 902, 68, 1511), *VINYL)
    s3d.at(frame, x=0, y=-34, z=0, anchor='-X-Y-Z')

    sight = s3d.box('window_sight_cut', 826, 108, 1435)          # through, 20 mm past both faces
    s3d.at(sight, x=38, y=-54, z=38, anchor='-X-Y-Z')
    pocket = s3d.box('window_glass_pocket_cut', 850, 39, 1460)    # open to the exterior face
    s3d.at(pocket, x=26, y=-54, z=25, anchor='-X-Y-Z')
    frame = s3d.cut(frame, sight, pocket)

    igu = s3d.material(s3d.box('window_igu', 850, 19, 1460), *GLASS, opacity=0.35)
    s3d.at(igu, x=26, y=-34, z=25, anchor='-X-Y-Z')                # y -34..-15, seated on the pocket floor

    return s3d.assembly('window_fixed_3050_vinyl', frame, igu)
