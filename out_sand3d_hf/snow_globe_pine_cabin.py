"""Winter pine-cabin snow globe with hollow glass dome (116x116x148mm)."""
import sand3d as s3d

WIDTH = 116
DEPTH = 116
HEIGHT = 148

WALNUT = ("walnut", "#5E3D24")
GLASS = ("glass", "#EAF5FA")
OAK = ("oak", "#7A5230")
PINE_LEAF = ("leaf", "#2D6838")
SNOW_WHITE = ("snow", "#F4F6F8")


def build():
    parts = []
    # Turned walnut plinth base (z=0..42)
    with s3d.facets(12):
        plinth_foot = s3d.at(s3d.material(s3d.cylinder("walnut_plinth_foot", WIDTH, 20), *WALNUT), z=0)
        plinth_neck = s3d.at(s3d.material(s3d.cylinder("walnut_plinth_neck", 96, 22), *WALNUT), z=20)
        snow_floor = s3d.at(s3d.material(s3d.cylinder("snow_floor_disc", 90, 10), *SNOW_WHITE), z=40)
    parts.extend([plinth_foot, plinth_neck, snow_floor])

    # Interior snow-capped oak log cabin and two pine trees inside cavity
    cabin_body = s3d.at(s3d.material(s3d.box("log_cabin_body", 32, 26, 22), *OAK), x=-10, y=4, z=50)
    cabin_roof = s3d.at(s3d.material(s3d.wedge("cabin_snow_roof", 36, 30, 14, top=4), *SNOW_WHITE), x=-10, y=4, z=72)
    parts.extend([cabin_body, cabin_roof])

    with s3d.facets(6):
        tree_1 = s3d.at(s3d.material(s3d.cone("pine_tree_1", 22, 34, d2=4), *PINE_LEAF), x=20, y=-10, z=50)
        tree_2 = s3d.at(s3d.material(s3d.cone("pine_tree_2", 18, 28, d2=4), *PINE_LEAF), x=18, y=16, z=50)
    parts.extend([tree_1, tree_2])

    # Hollow glass sphere shell (outer d=112mm, inner cavity d=100mm, z=36..148)
    with s3d.facets(10):
        outer_glass = s3d.at(s3d.sphere("glass_globe_outer", 112), z=36)
        inner_void = s3d.at(s3d.sphere("glass_globe_void", 100), z=42)
        glass_shell = s3d.material(s3d.cut(outer_glass, inner_void), *GLASS)
    parts.append(glass_shell)

    return s3d.assembly("snow_globe_pine_cabin", *parts)
