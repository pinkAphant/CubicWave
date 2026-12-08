"""Ceramic apothecary shaving bowl with lather puck and upright badger brush."""
import sand3d as s3d

CERAMIC = ("ceramic", "#2E4868")
FOAM = ("foam", "#F4F6F8")
WALNUT = ("walnut", "#6B482C")
BRUSH_TIP = ("snow", "#F4F6F8")

WIDTH = 108
DEPTH = 108
HEIGHT = 118


def build():
    with s3d.facets(12):
        # Hollowed ceramic shaving bowl (108 x 108 x 46)
        bowl_outer = s3d.at(
            s3d.material(s3d.cylinder("shaving_bowl", WIDTH, 46), *CERAMIC),
            x=0,
            y=0,
            z=0,
        )
        bowl_cav = s3d.at(
            s3d.cylinder("shaving_bowl_cav", 90, 36),
            x=0,
            y=0,
            z=12,
        )
        bowl = s3d.cut(bowl_outer, bowl_cav)

        # White lather puck inside bowl
        lather = s3d.at(
            s3d.material(s3d.cylinder("lather_puck", 76, 24), *FOAM),
            x=0,
            y=0,
            z=12,
        )

        # Upright walnut badger-hair shaving brush seated on lather puck
        brush_handle = s3d.at(
            s3d.material(s3d.cone("brush_handle", 22, 56, d2=16), *WALNUT),
            x=0,
            y=0,
            z=36,
        )
        brush_collar = s3d.at(
            s3d.material(s3d.cylinder("brush_collar", 24, 10), *WALNUT),
            x=0,
            y=0,
            z=92,
        )
        brush_head = s3d.at(
            s3d.material(s3d.dome("brush_head", 28, 16), *BRUSH_TIP),
            x=0,
            y=0,
            z=102,
        )

    return s3d.assembly("shaving_mug_badger_brush", bowl, lather, brush_handle, brush_collar, brush_head)
