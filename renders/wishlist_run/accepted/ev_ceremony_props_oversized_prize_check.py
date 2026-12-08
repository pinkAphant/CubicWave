"""Stylized low-poly oversized prize check on an oak A-frame easel."""
import sand3d as s3d

OAK = ("oak", "#8A5E36")
CHECK = ("plastic", "#F4F2EA")
TRIM = ("painted_metal", "#206838")


def build():
    parts = []
    # Oak A-frame easel (1650 x 580 x 1380)
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"easel_front_leg_{sx}", 48, 48, 1380), *OAK), x=sx * 780, y=-260, z=0, rx=-12))
        parts.append(s3d.at(s3d.material(s3d.box(f"easel_back_leg_{sx}", 48, 48, 1380), *OAK), x=sx * 780, y=260, z=0, rx=12))
        parts.append(s3d.at(s3d.material(s3d.box(f"easel_side_rail_{sx}", 40, 520, 40), *OAK), x=sx * 780, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("easel_crossbar", 1560, 40, 48), *OAK), y=-220, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("easel_top_bar", 1560, 40, 48), *OAK), y=-120, z=1320))

    # Oversized ceremonial check (1600 x 800)
    parts.append(s3d.at(s3d.material(s3d.box("giant_check_body", 1600, 24, 800), *CHECK), y=-240, z=460))
    parts.append(s3d.at(s3d.material(s3d.box("check_trim_top", 1600, 30, 40), *TRIM), y=-240, z=1220))
    parts.append(s3d.at(s3d.material(s3d.box("check_trim_bot", 1600, 30, 40), *TRIM), y=-240, z=460))
    parts.append(s3d.at(s3d.material(s3d.box("check_trim_l", 40, 30, 800), *TRIM), x=-780, y=-240, z=460))
    parts.append(s3d.at(s3d.material(s3d.box("check_trim_r", 40, 30, 800), *TRIM), x=780, y=-240, z=460))
    parts.append(s3d.at(s3d.material(s3d.box("check_pay_to_bar", 900, 16, 48), *TRIM), x=-200, y=-252, z=980))
    parts.append(s3d.at(s3d.material(s3d.box("check_amount_bar", 420, 16, 64), *TRIM), x=420, y=-252, z=620))

    return s3d.assembly("ev_ceremony_props_oversized_prize_check", *parts)
