"""C12 exact 3000 mm equilateral-triangle CCW spiral timber staircase."""
import math
import sand3d as s3d

WALNUT = ("walnut", "#5E3C24")
OAK = ("oak", "#BE8F58")
BIRCH = ("birch", "#EFEAE0")


def build():
    cx, cy = 0, -433
    parts = []
    with s3d.facets(8):
        newel = s3d.at(s3d.material(s3d.cylinder("walnut_newel_column", 220, 3000), *WALNUT), x=cx, y=cy, z=0)
        parts.append(newel)

    for name, vx, vy in [("v_bl", -1460, -1259), ("v_br", 1460, -1259), ("v_top", 0, 1259)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"tri_post_{name}", 80, 80, 920), *WALNUT), x=vx, y=vy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("tri_base_front", 2900, 52, 52), *WALNUT), y=-1259, z=8))
    parts.append(s3d.at(s3d.material(s3d.box("tri_base_tie", 52, 2500, 52), *WALNUT), x=0, y=0, z=8))

    for i in range(15):
        ang_deg = -150 + i * 16
        rad = math.radians(ang_deg)
        tz = 156 + i * 200
        tx = cx + round(450 * math.cos(rad))
        ty = cy + round(450 * math.sin(rad))
        parts.append(
            s3d.at(s3d.material(s3d.box(f"ccw_tread_{i}", 760, 280, 40), *OAK), x=tx, y=ty, z=tz, rz=ang_deg)
        )
        if i <= 10:
            bx = cx + round(810 * math.cos(rad))
            by = cy + round(810 * math.sin(rad))
            parts.append(
                s3d.at(s3d.material(s3d.box(f"birch_baluster_{i}", 28, 28, 760), *BIRCH), x=bx, y=by, z=tz + 40)
            )
            if i > 0:
                prev_rad = math.radians(ang_deg - 16)
                mx = cx + round(810 * math.cos((rad + prev_rad) / 2))
                my = cy + round(810 * math.sin((rad + prev_rad) / 2))
                parts.append(
                    s3d.at(
                        s3d.material(s3d.box(f"walnut_rail_{i}", 44, 280, 44), *WALNUT),
                        x=mx, y=my, z=tz + 680, rz=ang_deg - 8,
                    )
                )

    return s3d.assembly("c12_stair_spiral_tri_ccw_3m", *parts)
