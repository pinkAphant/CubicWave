"""Stylized low-poly aluminium-edged road-case coffin DJ booth on X-stand (1550x680x960mm)."""
import sand3d as s3d

CASE = ("painted_metal", "#1E2024")
ALU = ("aluminium", "#C4CCD4")
STEEL = ("steel", "#3A4048")
NEON = ("light", "#FF38A8")


def build():
    parts = []
    # X-stand legs at z=0..720
    for sx in (-620, 620):
        parts.append(s3d.at(s3d.material(s3d.box(f"xleg_a_{sx}", 44, 44, 780), *STEEL), x=sx, y=-220, z=0, rx=18))
        parts.append(s3d.at(s3d.material(s3d.box(f"xleg_b_{sx}", 44, 44, 780), *STEEL), x=sx, y=220, z=0, rx=-18))
    # Coffin-shaped road case body (z=720..920) + aluminium edge trim + lid (z=920..960)
    parts.append(s3d.at(s3d.material(s3d.box("coffin_body", 1550, 680, 200), *CASE), z=720))
    parts.append(s3d.at(s3d.material(s3d.box("coffin_lid", 1550, 680, 40), *CASE), z=920))
    parts.append(s3d.at(s3d.material(s3d.box("trim_front", 1550, 20, 24), *ALU), y=-330, z=908))
    parts.append(s3d.at(s3d.material(s3d.box("trim_back", 1550, 20, 24), *ALU), y=330, z=908))
    parts.append(s3d.at(s3d.material(s3d.box("trim_l", 20, 680, 24), *ALU), x=-765, z=908))
    parts.append(s3d.at(s3d.material(s3d.box("trim_r", 20, 680, 24), *ALU), x=765, z=908))
    # Two turntables + 4-channel mixer on top
    with s3d.facets(12):
        for sx in (-520, 520):
            parts.append(s3d.at(s3d.material(s3d.box(f"tt_deck_{sx}", 340, 420, 36), *STEEL), x=sx, z=960))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tt_platter_{sx}", 240, 24), *ALU), x=sx, z=996))
    parts.append(s3d.at(s3d.material(s3d.box("mixer", 380, 420, 48), *STEEL), z=960))
    parts.append(s3d.at(s3d.material(s3d.box("mixer_glow", 320, 24, 12), *NEON), z=1008))
    return s3d.assembly("ev_dj_booth_flight_case_coffin", *parts)
