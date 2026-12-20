"""Coiled white wired earbuds with twin earpieces, mic pill, and chrome plug."""
import sand3d as s3d

WHITE = ("rubber", "#ECEEF2")
CHROME = ("chrome", "#D6DCE2")


def build():
    parts = []
    with s3d.facets(8):
        # Twin contoured earpieces seated at z=0
        parts.append(s3d.at(s3d.material(s3d.sphere("earpiece_left", 22), *WHITE), x=-45, y=18, z=0))
        parts.append(s3d.at(s3d.material(s3d.sphere("earpiece_right", 22), *WHITE), x=45, y=18, z=0))
        # Inline mic pill
        parts.append(s3d.at(s3d.material(s3d.cylinder("inline_mic_pill", 14, 28), *WHITE), x=0, y=-22, z=4, ry=90))
        # 3.5 mm chrome plug
        parts.append(s3d.at(s3d.material(s3d.cylinder("chrome_plug", 10, 20), *CHROME), x=0, y=-44, z=11, rx=90))
        # Coiled white cable connecting earpieces, mic pill, and plug
        cable_pts = [
            (-45, 18, 11),
            (-32, 2, 11),
            (-18, -14, 11),
            (-10, -22, 11),
            (10, -22, 11),
            (18, -14, 11),
            (32, 2, 11),
            (45, 18, 11),
            (0, -22, 11),
            (0, -44, 11),
        ]
        parts.append(s3d.material(s3d.wire("tangled_white_cable", cable_pts, 10), *WHITE))
    return s3d.assembly("earbuds_wired_tangled", *parts)
