"""Ocean Drive porthole-ring neon motel tower with stepped base (1600x540x4700mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#28586B")
NEON_A = ("light", "#FF5288")
NEON_B = ("light", "#5CE8FF")
NEON_C = ("light", "#FFF066")
CONCRETE = ("concrete", "#D4C8B4")
CHROME = ("chrome", "#D2D8DE")
STEEL = ("steel", "#2E333B")


def build():
    parts = []
    # Art-deco stepped base and porthole ring tower
    parts.append(s3d.material(s3d.box("step1_1", 1100, 540, 260), *CONCRETE))
    parts.append(s3d.at(s3d.material(s3d.box("step2_2", 900, 440, 220), *CONCRETE), z=260))
    parts.append(s3d.at(s3d.material(s3d.box("tower_3", 760, 300, 3780), *BODY), z=480))
    parts.append(s3d.at(s3d.material(s3d.torus("porthole_4", 460, 54), *NEON_A), y=-150, z=1300, rx=90))
    parts.append(s3d.at(s3d.material(s3d.torus("porthole_b_5", 460, 54), *NEON_A), y=150, z=1300, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("inner_disc_6", 360, 340), *NEON_B), z=1300, rx=90))
    parts.append(s3d.at(s3d.material(s3d.torus("porthole_7", 460, 54), *NEON_A), y=-150, z=2220, rx=90))
    parts.append(s3d.at(s3d.material(s3d.torus("porthole_b_8", 460, 54), *NEON_A), y=150, z=2220, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("inner_disc_9", 360, 340), *NEON_B), z=2220, rx=90))
    parts.append(s3d.at(s3d.material(s3d.torus("porthole_10", 460, 54), *NEON_A), y=-150, z=3140, rx=90))
    parts.append(s3d.at(s3d.material(s3d.torus("porthole_b_11", 460, 54), *NEON_A), y=150, z=3140, rx=90))
    parts.append(s3d.at(s3d.material(s3d.cylinder("inner_disc_12", 360, 340), *NEON_B), z=3140, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("side_rib_l_13", 90, 340, 3600), *CHROME), x=-410, z=560))
    parts.append(s3d.at(s3d.material(s3d.box("side_rib_r_14", 90, 340, 3600), *CHROME), x=410, z=560))
    parts.append(s3d.at(s3d.material(s3d.dome("crown_dome_15", 740, 420), *NEON_C), z=4260))
    return s3d.assembly("neon_motel_sign_porthole_tower", *parts)
