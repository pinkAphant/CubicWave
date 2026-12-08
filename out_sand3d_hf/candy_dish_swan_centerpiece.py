import sand3d as s3d

WIDTH = 190
DEPTH = 128
HEIGHT = 168
GLASS = ("glass", "#E4F0F4")


def build():
    with s3d.facets(8):
        outer = s3d.material(s3d.loft("oval_fluted_swan_bowl", s3d.at(s3d.ellipse(104, 66), z=0), s3d.at(s3d.ellipse(156, 100), z=28), s3d.at(s3d.ellipse(176, 118), z=66)), *GLASS)
        cavity = s3d.loft("open_oval_candy_cavity", s3d.at(s3d.ellipse(84, 46), z=12), s3d.at(s3d.ellipse(140, 82), z=34), s3d.at(s3d.ellipse(156, 98), z=72))
        bowl = s3d.cut(outer, cavity)
        neck = s3d.material(s3d.wire("graceful_s_curve_swan_neck", [(65, 0, 42), (82, 0, 58), (86, 0, 91), (75, 0, 122), (55, 0, 145), (48, 0, 158)], 20), *GLASS)
        head = s3d.at(s3d.material(s3d.sphere("swan_head", 26), *GLASS), x=46, z=145)
        beak = s3d.at(s3d.material(s3d.cone("tapered_swan_beak", 16, 24, d2=5), *GLASS), x=33, z=151, ry=-90)
        left_wing = s3d.material(s3d.wire("left_swept_wing_rim", [(-72, -32, 52), (-40, -52, 76), (5, -58, 91), (53, -43, 76), (73, -25, 59)], 12), *GLASS)
        right_wing = s3d.material(s3d.wire("right_swept_wing_rim", [(-72, 32, 52), (-40, 52, 76), (5, 58, 91), (53, 43, 76), (73, 25, 59)], 12), *GLASS)
        tail = s3d.material(s3d.wire("raised_swan_tail", [(-68, 0, 44), (-78, 0, 65), (-85, 0, 78)], 16), *GLASS)
    return s3d.assembly("candy_dish_swan_centerpiece", bowl, neck, head, beak, left_wing, right_wing, tail)
