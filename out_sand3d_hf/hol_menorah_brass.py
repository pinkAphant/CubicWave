"""Classic nine-branched brass candelabra menorah with 9 candles and glowing flames."""
import sand3d as s3d

BASE_W = 150
BASE_D = 96
BASE_H1 = 16
BASE_H2 = 14
STEM_D = 22
ARM_T = 12
CUP_W = 26
CUP_H = 18
CANDLE_D = 16
CANDLE_H = 70
FLAME_D = 12
FLAME_H = 20

BRASS = ("brass", "#DBAE4E")
CANDLE_BLUE = ("plastic", "#26539C")
CANDLE_WHITE = ("plastic", "#F2EFE8")
FLAME = ("light", "#FFD25A")


def build():
    parts = []
    with s3d.facets(8):
        foot1 = s3d.material(s3d.extrude("menorah_foot_base", s3d.ellipse(BASE_W, BASE_D), BASE_H1), *BRASS)
        foot2 = s3d.material(s3d.extrude("menorah_foot_step", s3d.ellipse(110, 68), BASE_H2), *BRASS)
        parts.append(s3d.at(foot1, z=0))
        parts.append(s3d.at(foot2, z=BASE_H1))

    with s3d.facets(6):
        stem = s3d.material(s3d.cylinder("central_stem", STEM_D, 160), *BRASS)
        parts.append(s3d.at(stem, z=BASE_H1 + BASE_H2))

    # 4 symmetrical U-arched branch pairs: (x_offset, z_bottom)
    branches = [(36, 134), (71, 114), (106, 94), (142, 74)]
    cup_z = 170
    for idx, (bx, zb) in enumerate(branches, 1):
        span_w = bx * 2 + ARM_T
        riser_h = cup_z - (zb + ARM_T)
        parts.append(s3d.at(s3d.material(s3d.box(f"branch_bar_{idx}", span_w, ARM_T, ARM_T), *BRASS), z=zb))
        parts.append(s3d.at(s3d.material(s3d.box(f"branch_left_{idx}", ARM_T, ARM_T, riser_h), *BRASS), x=-bx, z=zb + ARM_T))
        parts.append(s3d.at(s3d.material(s3d.box(f"branch_right_{idx}", ARM_T, ARM_T, riser_h), *BRASS), x=bx, z=zb + ARM_T))

    # 8 outer cups + candles + flames, plus 1 elevated central shamash
    x_positions = [-142, -106, -71, -36, 0, 36, 71, 106, 142]
    for i, cx in enumerate(x_positions):
        is_shamash = (cx == 0)
        z_cup = 190 if is_shamash else cup_z
        c_h = 52 if is_shamash else CANDLE_H
        cup = s3d.material(s3d.box(f"candle_cup_{i+1}", CUP_W, CUP_W, CUP_H), *BRASS)
        parts.append(s3d.at(cup, x=cx, z=z_cup))

        c_mat = CANDLE_BLUE if (i % 2 == 0) else CANDLE_WHITE
        z_candle = z_cup + CUP_H
        with s3d.facets(6):
            candle = s3d.material(s3d.cylinder(f"candle_{i+1}", CANDLE_D, c_h), *c_mat)
            parts.append(s3d.at(candle, x=cx, z=z_candle))
        with s3d.facets(4):
            flame = s3d.material(s3d.cone(f"flame_{i+1}", FLAME_D, FLAME_H), *FLAME)
            parts.append(s3d.at(flame, x=cx, z=z_candle + c_h))

    return s3d.assembly("hol_menorah_brass", *parts)
