"""salvage_neon_open_transformer — 680x140x380 mm open neon hanger frame with buzz-box transformer."""
import sand3d as s3d

STEEL = ("steel", "#383C42")
PINK = ("light", "#FF4E8A")
CYAN = ("light", "#44DDFF")
BLACK = ("painted_metal", "#222428")


def build():
    parts = []
    # open rectangular hanger frame (680 x 140 x 380)
    for sx in (-330, 330):
        parts.append(s3d.at(s3d.material(s3d.box(f"frame_post_{sx}", 20, 20, 380), *STEEL), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("frame_top", 680, 20, 20), *STEEL), z=360))
    parts.append(s3d.at(s3d.material(s3d.box("frame_bottom", 680, 20, 20), *STEEL), z=0))
    # glowing pink and cyan bent neon bars
    parts.append(s3d.at(s3d.material(s3d.box("neon_pink_bar", 560, 16, 16), *PINK), z=250))
    parts.append(s3d.at(s3d.material(s3d.box("neon_cyan_bar", 560, 16, 16), *CYAN), z=120))
    # black transformer buzz-box seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("transformer_box", 120, 100, 90), *BLACK), x=200, z=20))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("transformer_coil", 70, 60), *BLACK), x=200, z=110))
    return s3d.assembly("salvage_neon_open_transformer", *parts)
