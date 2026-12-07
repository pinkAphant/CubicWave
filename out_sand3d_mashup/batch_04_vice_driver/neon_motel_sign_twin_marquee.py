"""Twin-post roadside motel marquee board with vacancy light box (2600x520x3800mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#1E3A5F")
NEON_A = ("light", "#FF6B35")
NEON_B = ("light", "#FFE66D")
NEON_C = ("light", "#FF2E63")
CONCRETE = ("concrete", "#8D99AE")
CHROME = ("chrome", "#D2D8DE")
STEEL = ("steel", "#2E333B")


def build():
    parts = []
    # Twin concrete footings and dual steel posts
    parts.append(s3d.at(s3d.material(s3d.box("foot_1", 420, 520, 240), *CONCRETE), x=-1050))
    parts.append(s3d.at(s3d.material(s3d.cylinder("post_2", 130, 3400), *STEEL), x=-1050, z=240))
    parts.append(s3d.at(s3d.material(s3d.sphere("finial_3", 170), *CHROME), x=-1050, z=3620))
    parts.append(s3d.at(s3d.material(s3d.box("foot_4", 420, 520, 240), *CONCRETE), x=1050))
    parts.append(s3d.at(s3d.material(s3d.cylinder("post_5", 130, 3400), *STEEL), x=1050, z=240))
    parts.append(s3d.at(s3d.material(s3d.sphere("finial_6", 170), *CHROME), x=1050, z=3620))
    # Upper illuminated marquee header and lower reader board
    parts.append(s3d.at(s3d.material(s3d.box("header_box_7", 2420, 300, 880), *BODY), z=2660))
    parts.append(s3d.at(s3d.material(s3d.box("header_glow_8", 2260, 320, 620), *NEON_A), z=2790))
    parts.append(s3d.at(s3d.material(s3d.box("reader_board_9", 2240, 260, 920), *CHROME), z=1520))
    parts.append(s3d.at(s3d.material(s3d.box("letter_strip_10", 2040, 280, 70), *NEON_B), z=1640))
    parts.append(s3d.at(s3d.material(s3d.box("letter_strip_11", 2040, 280, 70), *NEON_B), z=1830))
    parts.append(s3d.at(s3d.material(s3d.box("letter_strip_12", 2040, 280, 70), *NEON_B), z=2020))
    parts.append(s3d.at(s3d.material(s3d.box("letter_strip_13", 2040, 280, 70), *NEON_B), z=2210))
    parts.append(s3d.at(s3d.material(s3d.box("vacancy_pod_14", 1040, 240, 280), *BODY), z=1120))
    parts.append(s3d.at(s3d.material(s3d.box("vacancy_neon_15", 920, 260, 150), *NEON_C), z=1185))
    return s3d.assembly("neon_motel_sign_twin_marquee", *parts)
