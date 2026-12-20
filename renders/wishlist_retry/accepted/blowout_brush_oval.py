"""Oval heated blowout brush with vented ceramic barrel and perimeter bristles."""
import sand3d as s3d

METAL = ("painted_metal", "#26282E")
COPPER = ("copper", "#C87856")
BRISTLE = ("plastic", "#EAE6DC")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    # Rubber stand foot at z=0
    with s3d.facets(8):
        foot = s3d.at(s3d.material(s3d.cylinder("brush_stand_foot", 56, 12), *RUBBER), x=-105, z=0)
        parts.append(foot)

    # Angled rubber grip handle
    with s3d.facets(8):
        handle = s3d.at(
            s3d.material(s3d.cylinder("brush_grip_handle", 28, 140), *RUBBER),
            x=-105,
            z=12,
            ry=18,
        )
        parts.append(handle)

    # Copper neck collar
    with s3d.facets(12):
        collar = s3d.at(
            s3d.material(s3d.cylinder("brush_copper_collar", 36, 24), *COPPER),
            x=-62,
            z=128,
            ry=18,
        )
        parts.append(collar)

    # Vented ceramic barrel (hollowed with cut)
    with s3d.facets(18):
        barrel_outer = s3d.at(
            s3d.material(s3d.cylinder("brush_ceramic_barrel", 64, 210), *METAL),
            x=-48,
            z=148,
            ry=90,
        )
        barrel_bore = s3d.at(
            s3d.cylinder("brush_barrel_bore", 44, 214),
            x=-50,
            z=148,
            ry=90,
        )
        barrel = s3d.cut(barrel_outer, barrel_bore)
        parts.append(barrel)

    # Copper end cap
    with s3d.facets(18):
        end_cap = s3d.at(
            s3d.material(s3d.cylinder("brush_copper_endcap", 68, 16), *COPPER),
            x=158,
            z=148,
            ry=90,
        )
        parts.append(end_cap)

    # Perimeter tufted bristle rows (top, bottom, front, back)
    for sy in (-32, 32):
        bristles = s3d.at(
            s3d.material(s3d.box("brush_bristle_row_%d" % sy, 196, 10, 10), *BRISTLE),
            x=52,
            y=sy,
            z=143,
        )
        parts.append(bristles)
    for sz in (120, 176):
        bristles = s3d.at(
            s3d.material(s3d.box("brush_bristle_row_%d" % sz, 196, 10, 10), *BRISTLE),
            x=52,
            y=0,
            z=sz,
        )
        parts.append(bristles)

    return s3d.assembly("blowout_brush_oval", *parts)
