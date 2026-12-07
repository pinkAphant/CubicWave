"""Matched pair of ceramic coffee mugs side by side 230x130x104 mm."""
import sand3d as s3d

COBALT = ("ceramic", "#2D5C8F")
MUSTARD = ("ceramic", "#E2B142")


def _mug(name, color, cx):
    parts = []
    with s3d.facets(6):
        body = s3d.material(s3d.cylinder(name + "_body", 90, 104), *color)
        body = s3d.at(body, x=cx, z=0, rz=30)
        inner = s3d.material(s3d.cylinder(name + "_cavity", 66, 92), *color)
        inner = s3d.at(inner, x=cx, z=12, rz=30)
        body = s3d.cut(body, inner)
        parts.append(body)
    return parts


def build():
    parts = []
    parts += _mug("cobalt_mug", COBALT, -76)
    parts += _mug("mustard_mug", MUSTARD, 76)
    # cobalt mug's D-handle bridges +X across the gap into the mustard mug
    with s3d.facets(6):
        bridge = s3d.material(
            s3d.wire("cobalt_mug_bridge_handle",
                     [(-37, 0, 22), (10, 0, 28), (36, 0, 52), (10, 0, 78), (-37, 0, 82)], 10, fillet=6),
            *COBALT)
        parts.append(bridge)
        # mustard mug's D-handle swings naturally toward +Y
        mustard_handle = s3d.material(
            s3d.wire("mustard_mug_d_handle",
                     [(37, 0, 22), (37, -72, 26), (37, -80, 52), (37, -72, 78), (37, 0, 82)], 10, fillet=6),
            *MUSTARD)
        parts.append(mustard_handle)
    return s3d.assembly("kit_mug_pair_cluster", *parts)
