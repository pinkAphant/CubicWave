"""c12_stair_guardrail_3m: 3000x120x1050 straight interior stairwell perimeter guardrail.

Walnut (#5e3c24) end newel posts with pyramidal caps, molded walnut top cap rail,
birch (#f3f0e8) bottom shoe rail, and 18 evenly spaced square birch balusters.
"""
import sand3d as s3d

W, D, H = 3000, 120, 1050
POST_W, POST_D, POST_H = 110, 120, 995
CAP_H = 55
POST_X = W / 2 - POST_W / 2          # +/-1445
RAIL_L = 2 * (POST_X - POST_W / 2)   # 2780 between post inner faces
TOP_RAIL_H = 55
SHOE_H = 60
BAL_W = 35

WALNUT = ("walnut", "#5e3c24")
BIRCH = ("birch", "#f3f0e8")


def build():
    parts = []

    # End newel posts with pyramidal (tapered) caps.
    for i, px in enumerate((-POST_X, POST_X)):
        post = s3d.material(
            s3d.at(s3d.box(f"newel_post_{i}", POST_W, POST_D, POST_H), x=px, z=0), *WALNUT)
        cap = s3d.material(
            s3d.at(s3d.extrude(f"newel_cap_{i}", s3d.rect(POST_W, POST_D), CAP_H, taper=39),
                   x=px, z=POST_H), *WALNUT)
        parts.extend((post, cap))

    # Molded walnut top cap rail and birch bottom shoe rail.
    top_rail = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("top_cap_rail", RAIL_L, 90, TOP_RAIL_H),
                            z=H - TOP_RAIL_H), 8, "top"), *WALNUT)
    shoe_rail = s3d.material(
        s3d.at(s3d.box("shoe_rail", RAIL_L, 60, SHOE_H), z=0), *BIRCH)
    parts.extend((top_rail, shoe_rail))

    # 18 evenly spaced square birch balusters between shoe and cap rails.
    bal_h = (H - TOP_RAIL_H) - SHOE_H
    for i in range(18):
        bx = -1275 + i * 150
        parts.append(s3d.material(
            s3d.at(s3d.box(f"baluster_{i:02d}", BAL_W, BAL_W, bal_h), x=bx, z=SHOE_H), *BIRCH))

    return s3d.assembly("c12_stair_guardrail_3m", *parts)
