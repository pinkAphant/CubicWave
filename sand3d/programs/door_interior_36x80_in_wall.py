"""Interior 36 x 80 in prehung door with three brass hinge knuckles in a cut wall rough opening.

Piece ID: `door_interior_36x80_in_wall`
Target bounding-box extents (sorted mm): 150 x 1830 x 2438 mm (floor seated at z = 0)
Required named joints (`s3d.joint`): leaf_hinge
"""
import sand3d as s3d

PINE = ("pine", "#EFE9DD")
LEAF = ("pine", "#F4F1EA")
WALL = ("concrete", "#E6E2DA")
BRASS = ("brass", "#C9A24B")

PIECE_META = {"colliderMode": "trimesh"}


def _box_corners(name: str, x0: int, y0: int, z0: int, x1: int, y1: int, z1: int, mat=PINE):
    ob = s3d.box(name, x1 - x0, y1 - y0, z1 - z0)
    s3d.at(ob, x=x0, y=y0, z=z0, anchor="-X-Y-Z")
    return s3d.material(ob, *mat)


def build():
    wall = _box_corners("wall_panel", -915, -58, 0, 915, 58, 2438, WALL)
    ro = s3d.box("wall_rough_opening_cut", 966, 156, 2116)
    s3d.at(ro, x=-483, y=-78, z=-20, anchor="-X-Y-Z")
    wall = s3d.cut(wall, ro)

    jamb_hinge = _box_corners("jamb_hinge", -483, -62, 0, -459, 62, 2057)
    jamb_latch = _box_corners("jamb_latch", 460, -62, 0, 483, 62, 2057)
    lintel = _box_corners("lintel_head_jamb", -483, -62, 2057, 483, 62, 2096)

    # Door stops stepped 4 mm inside jamb rabbet so stop and casing faces stay distinct
    stop_hinge = _box_corners("jamb_stop_hinge", -459, -13, 0, -447, 19, 2045)
    stop_latch = _box_corners("jamb_stop_latch", 448, -13, 0, 460, 19, 2045)
    stop_head = _box_corners("lintel_stop", -459, -13, 2045, 460, 19, 2057)

    casing = []
    for side, (y0, y1) in (("front", (62, 75)), ("back", (-75, -62))):
        casing.append(_box_corners(f"casing_{side}_hinge", -520, y0, 0, -463, y1, 2057))
        casing.append(_box_corners(f"casing_{side}_latch", 464, y0, 0, 521, y1, 2057))
        casing.append(_box_corners(f"casing_{side}_head", -520, y0, 2057, 521, y1, 2114))

    # Three physical brass hinge barrels bridge jamb_hinge (x=-459) across the 2 mm gap to door_leaf (x=-457)
    knuckles_static = []
    leaf_knuckles = []
    with s3d.facets(12):
        for idx, hz in enumerate((280, 1020, 1760)):
            kn = s3d.material(s3d.cylinder(f"hinge_barrel_jamb_{idx}", 14, 48), *BRASS)
            knuckles_static.append(s3d.at(kn, x=-458, y=54, z=hz))
        for idx, hz in enumerate((328, 1068, 1808)):
            lkn = s3d.material(s3d.cylinder(f"hinge_barrel_leaf_{idx}", 14, 42), *BRASS)
            leaf_knuckles.append(s3d.at(lkn, x=-458, y=54, z=hz))

    leaf_panel = _box_corners("door_leaf_panel", -457, 19, 22, 457, 54, 2054, LEAF)
    handle_front = _box_corners("door_lever_front", 370, 54, 980, 435, 72, 1002, BRASS)
    handle_back = _box_corners("door_lever_back", 370, 1, 980, 435, 19, 1002, BRASS)

    leaf = s3d.group("door_leaf", leaf_panel, handle_front, handle_back, *leaf_knuckles)
    s3d.joint("leaf_hinge", leaf, on=s3d.bbox(jamb_hinge, "+X+Y-Z"), kind="revolute", axis="Z", range=(0, 90))

    return s3d.assembly(
        "door_interior_36x80_in_wall",
        wall,
        jamb_hinge,
        jamb_latch,
        lintel,
        stop_hinge,
        stop_latch,
        stop_head,
        *casing,
        *knuckles_static,
        leaf,
    )
