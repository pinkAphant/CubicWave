"""Chunky harvest autumn pumpkin with 8 ribbed oval lobes and twisted bark stem."""
import math
import sand3d as s3d

DIA = 280
BODY_H = 196

ORANGE = ("plastic", "#E47124")
BARK = ("bark", "#5E4328")


def build():
    parts = []
    core_d = 236
    lobe_w = 124
    lobe_d = 96
    offset_r = DIA // 2 - lobe_w // 2
    with s3d.facets(6):
        c0 = s3d.at(s3d.circle(142), z=0)
        c1 = s3d.at(s3d.circle(core_d), z=BODY_H // 2)
        c2 = s3d.at(s3d.circle(136), z=BODY_H)
        parts.append(s3d.at(s3d.material(s3d.loft("pumpkin_core", c0, c1, c2), *ORANGE), z=0))

        for i in range(8):
            z_off = 4 if (i % 2 == 0) else 8
            rib_h = BODY_H - 2 * z_off
            s_bot = s3d.at(s3d.ellipse(68, 52), z=0)
            s_mid = s3d.at(s3d.ellipse(lobe_w, lobe_d), z=rib_h // 2)
            s_top = s3d.at(s3d.ellipse(68, 52), z=rib_h)
            ang = 45 * i
            rad = math.radians(ang)
            lx = int(round(offset_r * math.cos(rad)))
            ly = int(round(offset_r * math.sin(rad)))
            lobe = s3d.material(s3d.loft(f"pumpkin_lobe_{i+1}", s_bot, s_mid, s_top), *ORANGE)
            parts.append(s3d.at(lobe, x=lx, y=ly, z=z_off, rz=ang))

        # Two-segment curved bark stem (total height ~250 mm)
        stem_lower = s3d.material(s3d.cone("stem_lower", 38, 34, d2=26), *BARK)
        stem_upper = s3d.material(s3d.cone("stem_upper", 26, 30, d2=14), *BARK)
        parts.append(s3d.at(stem_lower, z=BODY_H - 8, ry=8))
        parts.append(s3d.at(stem_upper, x=6, z=BODY_H + 22, ry=22, rx=10))

    return s3d.assembly("hol_pumpkin_whole", *parts)
