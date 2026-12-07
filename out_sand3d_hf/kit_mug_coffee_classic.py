"""Chunky tomato-red ceramic coffee mug with D-handle 126x92x104 mm."""
import sand3d as s3d

RED = ("ceramic", "#D44D36")


def build():
    parts = []
    with s3d.facets(8):
        # 12-gon mug, hollowed leaving >=10 mm wall and base
        mug = s3d.material(s3d.cylinder("tomato_red_mug", 92, 104), *RED)
        mug = s3d.at(mug, z=0)
        inner = s3d.material(s3d.cylinder("mug_inner_cavity", 66, 92), *RED)
        inner = s3d.at(inner, z=12)
        mug = s3d.cut(mug, inner)
        parts.append(mug)
    # stout D-shaped loop handle in the XZ plane, rooted inside the side wall
    with s3d.facets(8):
        handle = s3d.material(
            s3d.wire("ceramic_d_handle",
                     [(40, 0, 20), (66, 0, 24), (75, 0, 52), (66, 0, 80), (40, 0, 84)], 10, fillet=8),
            *RED)
    parts.append(handle)
    return s3d.assembly("kit_mug_coffee_classic", *parts)
