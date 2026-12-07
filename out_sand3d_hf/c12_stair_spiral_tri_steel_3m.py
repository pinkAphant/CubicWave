"""C12 exact 3000 mm equilateral-triangle industrial spiral steel staircase."""
import math
import sand3d as s3d

STEEL = ("steel", "#5C636B")
GALV = ("steel", "#777E86")
YELLOW = ("painted_metal", "#DFB428")


def build():
    cx, cy = 0, -433
    parts = []
    with s3d.facets(12):
        col = s3d.at(s3d.material(s3d.cylinder("galv_center_column", 160, 3000), *GALV), x=cx, y=cy, z=0)
        parts.append(col)

    for name, vx, vy in [("v_bl", -1460, -1259), ("v_br", 1460, -1259), ("v_top", 0, 1259)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"steel_post_{name}", 80, 80, 920), *GALV), x=vx, y=vy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("steel_base_front", 2900, 52, 40), *GALV), y=-1259, z=8))
    parts.append(s3d.at(s3d.material(s3d.box("steel_base_tie", 52, 2500, 40), *GALV), x=0, y=0, z=8))

    for i in range(15):
        ang_deg = -30 - i * 16
        rad = math.radians(ang_deg)
        tz = 156 + i * 200
        tx = cx + round(450 * math.cos(rad))
        ty = cy + round(450 * math.sin(rad))
        parts.append(
            s3d.at(s3d.material(s3d.box(f"steel_tread_{i}", 760, 280, 36), *STEEL), x=tx, y=ty, z=tz, rz=ang_deg)
        )
        nx = tx + round(120 * math.sin(rad))
        ny = ty - round(120 * math.cos(rad))
        parts.append(
            s3d.at(s3d.material(s3d.box(f"nosing_{i}", 740, 28, 12), *YELLOW), x=nx, y=ny, z=tz + 30, rz=ang_deg)
        )
        if i <= 10:
            bx = cx + round(810 * math.cos(rad))
            by = cy + round(810 * math.sin(rad))
            parts.append(
                s3d.at(s3d.material(s3d.box(f"steel_baluster_{i}", 26, 26, 760), *GALV), x=bx, y=by, z=tz + 36)
            )
            if i > 0:
                prev_rad = math.radians(ang_deg + 16)
                mx = cx + round(810 * math.cos((rad + prev_rad) / 2))
                my = cy + round(810 * math.sin((rad + prev_rad) / 2))
                parts.append(
                    s3d.at(
                        s3d.material(s3d.box(f"steel_rail_{i}", 36, 280, 36), *GALV),
                        x=mx, y=my, z=tz + 680, rz=ang_deg + 8,
                    )
                )

    return s3d.assembly("c12_stair_spiral_tri_steel_3m", *parts)
