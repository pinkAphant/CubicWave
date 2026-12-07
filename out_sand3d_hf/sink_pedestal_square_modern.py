"""Modern square-column ceramic pedestal sink 560x460x860mm."""
import sand3d as s3d

CERAMIC = ("ceramic", "#F5F6F7")
STEEL = ("steel", "#2F3338")


def build():
    sec1 = s3d.at(s3d.rect(240, 220, chamfer=20), z=0)
    sec2 = s3d.at(s3d.rect(330, 270, chamfer=24), z=700)
    column = s3d.loft("square_pedestal_column", sec1, sec2)
    s3d.material(column, *CERAMIC)

    basin = s3d.box("rect_basin", 560, 460, 140)
    bowl_tool = s3d.at(s3d.box("bowl_tool", 460, 300, 117), z=23)
    basin = s3d.cut(basin, bowl_tool)
    s3d.material(basin, *CERAMIC)
    s3d.at(basin, z=700)

    with s3d.facets(12):
        drain = s3d.at(s3d.material(s3d.cylinder("pop_up_drain", 66, 37), *STEEL), z=698)
    base = s3d.at(s3d.material(s3d.box("mixer_base", 50, 40, 56), *STEEL), y=200, z=804)
    chute = s3d.at(s3d.material(s3d.box("waterfall_chute", 40, 90, 20), *STEEL), y=155, z=836)
    with s3d.facets(10):
        lever = s3d.wire("mixer_lever", [(18, 200, 848), (120, 200, 848)], 18)
    s3d.material(lever, *STEEL)

    return s3d.assembly("sink_pedestal_square_modern", column, basin, drain, base, chute, lever)
