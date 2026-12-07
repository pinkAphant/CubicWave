"""Rusted red octagonal roadside STOP sign on galvanized steel pipe with concrete collar (780x260x2340 mm)."""
import sand3d as s3d

STOP_RED = ("painted_metal", "#A82822")
WHT = ("painted_metal", "#D4CFC4")
PIPE = ("steel", "#7A8086")
CONC = ("concrete", "#9A968C")


def build():
    parts = []
    with s3d.facets(16):
        parts.append(s3d.material(s3d.cylinder("conc_foot", 260, 110), *CONC))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pipe_post", 68, 2240), *PIPE), z=0))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("oct_outer", 770, 18), *WHT), y=-42, z=1960, rx=90, ry=22.5))
        parts.append(s3d.at(s3d.material(s3d.cylinder("oct_red", 720, 12), *STOP_RED), y=-48, z=1960, rx=90, ry=22.5))
    parts.append(s3d.at(s3d.material(s3d.box("text_band", 440, 10, 135), *WHT), y=-54, z=1895))
    asm = s3d.assembly("highway_sign_stop_octagon", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
