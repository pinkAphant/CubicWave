"""Tabletop hammered brass champagne tub with ice and two chilled bottles."""
import sand3d as s3d

BRASS = ("brass", "#C99A3B")
ICE = ("glass", "#D8F0F8")
BOTTLE = ("glass", "#2E5232")
FOIL = ("brass", "#E0B84C")

WIDTH = 380
DEPTH = 260
HEIGHT = 240


def build():
    parts = []
    with s3d.facets(10):
        # Oval brass ice tub seated at z=0
        tub_outer = s3d.at(s3d.extrude("brass_tub_outer", s3d.ellipse(260, 180), 110), z=0)
        tub_cut = s3d.at(s3d.extrude("brass_tub_cut", s3d.ellipse(236, 156), 100), z=14)
        tub = s3d.material(s3d.cut(tub_outer, tub_cut), *BRASS)
        parts.append(tub)

        # Side handles
        for side, hx in [("left", -142), ("right", 142)]:
            handle = s3d.at(s3d.material(s3d.box(f"tub_handle_{side}", 24, 64, 16), *BRASS), x=hx, z=76)
            parts.append(handle)

        # Glass ice chunks inside tub
        for idx, (ix, iy) in enumerate([(-45, -20), (40, 25), (0, 35), (-20, -40), (50, -30)]):
            chunk = s3d.at(s3d.material(s3d.box(f"ice_chunk_{idx}", 34, 34, 34), *ICE), x=ix, y=iy, z=14)
            parts.append(chunk)

        # Two chilled sparkling wine bottles standing upright in tub (z=14..240)
        for side, bx in [("left", -56), ("right", 56)]:
            with s3d.facets(8):
                body = s3d.at(s3d.material(s3d.cylinder(f"bottle_body_{side}", 72, 150), *BOTTLE), x=bx, y=0, z=14)
                neck = s3d.at(s3d.material(s3d.cylinder(f"bottle_neck_{side}", 28, 76), *BOTTLE), x=bx, y=0, z=164)
                foil = s3d.at(s3d.material(s3d.cylinder(f"bottle_foil_{side}", 32, 32), *FOIL), x=bx, y=0, z=208)
                parts.extend([body, neck, foil])

    return s3d.assembly("sd_champagne_bucket_brass_tabletop_tub", *parts)
