"""Interior 36 x 80 in door, prehung on 3/4 in jambs, in a wall with a cut rough opening.

Piece ID: `door_interior_36x80_in_wall`
Target bounding-box extents (sorted mm): 150 x 1830 x 2438 mm (floor seated at z = 0)
Required named joints (`s3d.joint`): leaf_hinge

Sizes (inch source -> mm used):
  leaf 36 x 80 in, 1-3/8 in thick -> 914 x 2032 x 35   (Fine Homebuilding, "Ordering doors")
  jamb stock 3/4 in -> 19; jamb width 4-9/16 in -> 116 (Hunker; Fine Homebuilding; Owens Corning)
  rough opening = door + 2 in wide, + 2-1/2 in tall -> 965 x 2096 (Hunker)
  side jambs 81 in for an 82-1/2 in rough opening -> 2057 (Hunker)
  gaps: hinge ~1/16 in, latch 1/8 in, head 1/8 in -> 2 / 3 / 3 (Fine Homebuilding forum, carpenters)
  stop 7/16 x 1-1/4 in -> 11 x 32 (WM937 stop moulding)
  casing 11/16 x 2-1/4 in -> 17 x 57 (WM356 colonial casing)
Derived, not sourced: floor gap 22 = 2057 - 3 - 2032; shim space 4 mm per side and 20 mm at the head.
Check: clear width at 90 deg, door face to stop = 873 mm (34.4 in) >= 32 in (ADA 404.2.3).
Chosen for display, not a standard: the wall panel is 1830 wide x 2438 tall.
Wall thickness = jamb width, so the jamb finishes flush with both wall faces.
"""
import sand3d as s3d

PINE = ('pine', '#efe9dd')
LEAF = ('pine', '#f4f1ea')
WALL = ('concrete', '#e6e2da')

PIECE_META = {"colliderMode": "trimesh"}   # a box collider on the cut wall would fill the doorway


def part(name, x0, y0, z0, x1, y1, z1, mat=PINE):
    """A box from corner (x0, y0, z0) to corner (x1, y1, z1)."""
    ob = s3d.box(name, x1 - x0, y1 - y0, z1 - z0)
    s3d.at(ob, x=x0, y=y0, z=z0, anchor='-X-Y-Z')
    return s3d.material(ob, *mat)


def build():
    # wall with the rough opening cut through its full depth (cutter 20 mm past every face)
    wall = part('wall_panel', -915, -58, 0, 915, 58, 2438, WALL)
    ro = s3d.box('wall_rough_opening_cut', 965, 156, 2116)
    s3d.at(ro, x=-482, y=-78, z=-20, anchor='-X-Y-Z')
    wall = s3d.cut(wall, ro)

    jamb_hinge = part('jamb_hinge', -478, -58, 0, -459, 58, 2057)
    jamb_latch = part('jamb_latch', 460, -58, 0, 479, 58, 2057)
    lintel = part('lintel_head_jamb', -478, -58, 2057, 479, 58, 2076)

    # stops: 11 mm proud of the jamb faces, 32 mm along the jamb, the closed leaf rests on y = 23
    stop_hinge = part('jamb_stop_hinge', -459, -9, 0, -448, 23, 2057)
    stop_latch = part('jamb_stop_latch', 449, -9, 0, 460, 23, 2057)
    stop_head = part('lintel_stop', -448, -9, 2046, 449, 23, 2057)

    # casing on both faces covers the shim space and ties jambs to the wall
    casing = []
    for side, (y0, y1) in (('front', (58, 75)), ('back', (-75, -58))):
        casing.append(part(f'casing_{side}_hinge', -516, y0, 0, -459, y1, 2057))
        casing.append(part(f'casing_{side}_latch', 460, y0, 0, 517, y1, 2057))
        casing.append(part(f'casing_{side}_head', -516, y0, 2057, 517, y1, 2114))

    # leaf: 2 mm hinge gap, 3 mm latch and head gaps, flush with the +Y jamb edge
    leaf = part('door_leaf', -457, 23, 22, 457, 58, 2054, LEAF)
    s3d.joint('leaf_hinge', leaf, on=s3d.bbox(jamb_hinge, '+X+Y-Z'), axis='Z', range=(0, 90))

    return s3d.assembly('door_interior_36x80_in_wall', wall, jamb_hinge, jamb_latch, lintel,
                        stop_hinge, stop_latch, stop_head, *casing, leaf)
