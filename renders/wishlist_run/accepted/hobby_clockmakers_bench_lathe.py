"""Precision miniature watchmaker's bench lathe."""
import sand3d as s3d

STEEL = ("steel", "#2C3036")
CHROME = ("chrome", "#DCE2E8")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Steel bed rails seated at z=0
    for side, sy in (("front", -1), ("back", 1)):
        parts.append(s3d.at(s3d.material(s3d.box(f"bed_rail_{side}", 360, 24, 48), *STEEL), y=sy * 66, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("bed_cross_tie", 320, 108, 24), *STEEL), z=24))

    # Chrome headstock with 3-jaw chuck
    parts.append(s3d.at(s3d.material(s3d.box("headstock", 96, 110, 110), *CHROME), x=-118, z=48))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("chuck_body", 56, 44), *CHROME), x=-66, z=104, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spindle_nose", 24, 36), *BRASS), x=-22, z=104, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tailstock_wheel", 48, 22), *CHROME), x=146, z=104, ry=90))

    # Handwheel tailstock + tool rest
    parts.append(s3d.at(s3d.material(s3d.box("tailstock", 64, 84, 72), *CHROME), x=118, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("tool_rest_post", 18, 18, 64), *STEEL), x=10, y=-66, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("tool_rest_bar", 110, 24, 14), *CHROME), x=10, y=-78, z=112))

    return s3d.assembly("hobby_clockmakers_bench_lathe", *parts)
