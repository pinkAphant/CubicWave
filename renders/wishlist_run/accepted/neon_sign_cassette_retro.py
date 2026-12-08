"""Synthwave plastic cassette tape neon sign seated at z=0."""
import sand3d as s3d

SHELL = ("plastic", "#22252A")
PINK = ("light", "#FF44CC")
CYAN = ("light", "#48E8FF")


def build():
    parts = []
    # Twin bottom support feet at z=0
    for sx in (-220, 220):
        parts.append(s3d.at(s3d.material(s3d.box(f"foot_{sx}", 44, 44, 24), *SHELL), x=sx, y=0, z=0))

    # Hollowed cassette shell (620 x 400 x 60)
    shell_outer = s3d.at(s3d.material(s3d.box("cassette_shell", 620, 400, 60), *SHELL), z=24)
    shell_cut = s3d.at(s3d.box("cassette_cut", 560, 340, 44), z=32)
    parts.append(s3d.cut(shell_outer, shell_cut))

    # Pink neon outer cassette outline on front face (y=-200)
    parts.append(s3d.at(s3d.material(s3d.box("neon_top", 580, 12, 16), *PINK), y=-206, z=390))
    parts.append(s3d.at(s3d.material(s3d.box("neon_bot", 580, 12, 16), *PINK), y=-206, z=30))
    parts.append(s3d.at(s3d.material(s3d.box("neon_l", 16, 12, 344), *PINK), x=-292, y=-206, z=46))
    parts.append(s3d.at(s3d.material(s3d.box("neon_r", 16, 12, 344), *PINK), x=292, y=-206, z=46))

    # Cyan neon twin tape reels
    with s3d.facets(8):
        for sx in (-140, 140):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"reel_{sx}", 140, 14), *CYAN), x=sx, y=-200, z=224, rx=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"hub_{sx}", 56, 18), *SHELL), x=sx, y=-204, z=196, rx=90))

    # Center label window
    parts.append(s3d.at(s3d.material(s3d.box("label_window", 240, 14, 120), *PINK), y=-207, z=240))

    return s3d.assembly("neon_sign_cassette_retro", *parts)
