"""Single-pylon pastel pink & cyan neon motel arrow sign (1800x460x4200mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#222834")
NEON_A = ("light", "#FF42A8")
NEON_B = ("light", "#22E8E8")
NEON_C = ("light", "#F4D03F")
CONCRETE = ("concrete", "#9AA0A6")
CHROME = ("chrome", "#D2D8DE")
STEEL = ("steel", "#2E333B")


def build():
    parts = []
    # Stepped concrete plinth and vertical steel pylon
    parts.append(s3d.material(s3d.box("plinth_base_1", 800, 460, 260), *CONCRETE))
    parts.append(s3d.at(s3d.material(s3d.box("plinth_cap_2", 680, 380, 120), *CONCRETE), z=260))
    parts.append(s3d.at(s3d.material(s3d.cylinder("main_pole_3", 160, 3820), *STEEL), x=-220, z=380))
    # Main motel sign cabinet and neon arrow fin
    parts.append(s3d.at(s3d.material(s3d.box("cabinet_4", 1240, 260, 1500), *BODY), x=120, z=2100))
    parts.append(s3d.at(s3d.material(s3d.box("neon_border_t_5", 1180, 280, 46), *NEON_A), x=120, z=3560))
    parts.append(s3d.at(s3d.material(s3d.box("neon_border_b_6", 1180, 280, 46), *NEON_A), x=120, z=2100))
    parts.append(s3d.at(s3d.material(s3d.box("neon_bar_7", 980, 286, 68), *NEON_B), x=120, z=2380))
    parts.append(s3d.at(s3d.material(s3d.box("neon_bar_8", 980, 286, 68), *NEON_B), x=120, z=2720))
    parts.append(s3d.at(s3d.material(s3d.box("neon_bar_9", 980, 286, 68), *NEON_B), x=120, z=3060))
    parts.append(s3d.at(s3d.material(s3d.box("arrow_shaft_10", 1500, 180, 220), *BODY), x=120, z=3700))
    parts.append(s3d.at(s3d.material(s3d.wedge("arrow_head_11", 320, 200, 420), *NEON_C), x=860, z=3600, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("vacancy_box_12", 760, 220, 320), *BODY), x=160, z=1560))
    parts.append(s3d.at(s3d.material(s3d.box("vacancy_glow_13", 680, 240, 180), *NEON_C), x=160, z=1630))
    return s3d.assembly("neon_motel_sign_arrow_pylon", *parts)
