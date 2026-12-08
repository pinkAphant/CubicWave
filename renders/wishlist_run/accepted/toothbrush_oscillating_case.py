"""Round-head oscillating electric toothbrush beside its open travel hard-case."""
import sand3d as s3d

WHITE = ("plastic", "#F2F4F6")
TEAL = ("rubber", "#42B8C4")
CASE = ("plastic", "#2C323B")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("brush_handle", 34, 168), *WHITE), x=-28, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("brush_grip", 36, 48), *TEAL), x=-28, z=62))
        parts.append(s3d.at(s3d.material(s3d.cylinder("brush_neck", 20, 28), *WHITE), x=-28, z=168))
        parts.append(s3d.at(s3d.material(s3d.cylinder("brush_head", 24, 36), *WHITE), x=-28, z=196))
        parts.append(s3d.at(s3d.material(s3d.cylinder("brush_bristles", 20, 10), *TEAL), x=-28, z=222))
        parts.append(s3d.at(s3d.material(s3d.cylinder("case_bottom", 68, 22), *CASE), x=48, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("case_lid", 68, 22), *CASE), x=48, z=210))
        parts.append(s3d.at(s3d.material(s3d.cylinder("case_hinge", 12, 48), *CASE), x=48, y=30, z=110))
    return s3d.assembly("toothbrush_oscillating_case", *parts)
