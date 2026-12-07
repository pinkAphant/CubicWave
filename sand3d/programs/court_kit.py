"""Shared C12 court-strip and metric sports-prop geometry (WO-C12-027)."""
import math

import sand3d as s3d

SLAB_TOP = 120
PAINT_THICKNESS = 2
PAINT_WIDTH = 50
CONCRETE = ("concrete", "#627d82")
PAINT = ("painted_metal", "#f1ead8")
STEEL = ("steel", "#46545c")
ORANGE = ("painted_metal", "#e66d17")
WHITE = ("painted_metal", "#eee9dc")
DARK = ("painted_metal", "#20272c")
GLASS = ("glass", "#a9c7d4")
BLUE = ("painted_metal", "#2876a8")


def court_meta(name, classification, mount_type, **extra):
    scene = {
        "workOrder": "WO-C12-027",
        "classification": classification,
        "units": "mm-authored / m-exported",
        "mounts": [{"name": "ground_mount", "type": mount_type, "originMm": [0, 0, 0], "normal": [0, 0, 1]}],
    }
    scene.update(extra)
    return {"scene_extras": scene}


def at_box(name, w, d, h, x=0, y=0, z=0):
    return s3d.at(s3d.box(name, w, d, h), x=x, y=y, z=z)


def paint_segment(name, a, b, width=PAINT_WIDTH):
    """Axis-aligned 50 mm paint inlay; endpoints are local millimetres.

    The caller partitions lines at tile boundaries and trims T-junctions, so
    neighboring inlays touch without coplanar overlap.
    """
    x0, y0 = a
    x1, y1 = b
    if abs(y1 - y0) < 1e-9:
        ob = at_box(name, abs(x1 - x0), width, PAINT_THICKNESS,
                    x=(x0 + x1) / 2.0, y=y0, z=SLAB_TOP)
    elif abs(x1 - x0) < 1e-9:
        ob = at_box(name, width, abs(y1 - y0), PAINT_THICKNESS,
                    x=x0, y=(y0 + y1) / 2.0, z=SLAB_TOP)
    else:
        raise ValueError("court paint uses axis-aligned segments to preserve C12 yaw")
    return s3d.material(ob, *PAINT)


def build_strip(width, depth, segments=(), name="court_strip", pad=False):
    slab = s3d.material(at_box("court_slab", width, depth, SLAB_TOP), *CONCRETE)
    parts = [slab]
    for index, segment in enumerate(segments):
        a, b = segment[:2]
        width = segment[2] if len(segment) > 2 else PAINT_WIDTH
        parts.append(paint_segment(f"court_paint_{index}", a, b, width))
    if pad:
        for i, (x, y) in enumerate(((-350, 250), (350, 250), (-350, 850), (350, 850))):
            bolt = s3d.at(s3d.cylinder(f"hoop_anchor_bolt_{i}", 60, 25), x=x, y=y, z=SLAB_TOP)
            parts.append(s3d.material(bolt, *STEEL))
    return s3d.assembly(name, *parts)


def build_bench():
    parts = []
    for x in (-700, 700):
        parts.append(s3d.material(at_box(f"court_bench_leg_{x}", 90, 500, 430, x=x), *STEEL))
    for i, y in enumerate((-210, 0, 210)):
        parts.append(s3d.material(at_box(f"court_bench_slat_{i}", 1800, 160, 60, y=y, z=430), *BLUE))
    parts.append(s3d.material(at_box("court_bench_back", 1800, 70, 400, y=260, z=500), *BLUE))
    return s3d.assembly("court_bench", *parts)
