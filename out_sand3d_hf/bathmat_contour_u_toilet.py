"""bathmat_contour_u_toilet — 560 x 520 x 22mm U-shaped contour bathmat, open U-notch facing +Y.

Chamfered plush cotton mat (22mm thick total on 10mm rubber backing, fabric #C7B9A6, rubber #D9D3C8)
cut cleanly with a 240mm wide semicircular rear pedestal recess. Open U-notch facing +Y, y 0..520
(100 full width of the mat, 420 open to the pedestal) with a 40mm front lip and a 100mm rear lip
over the recess. Floor z = 0.
"""
import math

import sand3d as s3d

W, D, H = 560, 520, 22

PIECE_META = {
    "dynamic_root": True,
    "root_node": "body",
    "mass_kg": {"body": 2.8},
    "root_extras": {
        "propRole": "bathmat_contour_u_toilet",
        "socketType": "floor",
        "contactDots": [],
    },
}


def build():
    # Chamfered plush cotton mat (22mm thick total on 10mm rubber backing, fabric #C7B9A6, rubber #D9D3C8)
    # Cut cleanly with a 240mm wide semicircular rear pedestal recess
    body = s3d.chamfer(s3d.at(s3d.box("body", 560, 520, 22), y=260, z=0),
                       6, ["top", "side"])
    body = s3d.material(body, "fabric", color="#C7B9A6")

    # 240mm wide semicircular rear pedestal recess, 100 full width of the mat, 420 open to the pedestal
    # Open U-notch facing +Y, y 0..520 (100 full width of the mat, 420 open to the pedestal)
    # 40mm front lip and a 100mm rear lip over the recess
    # Floor z = 0
    recess = s3d.at(s3d.extrude("pedestal_recess", s3d.polygon(8, 240), 440),
                    rx=90, y=220, z=10)
    body = s3d.cut(body, recess)

    return s3d.assembly("bathmat_contour_u_toilet", body)
