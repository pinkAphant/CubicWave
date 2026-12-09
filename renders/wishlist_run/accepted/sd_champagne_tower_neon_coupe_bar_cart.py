"""Gold rolling champagne bar cart with coupe pyramid and heart accent."""
import sand3d as s3d

BRASS = ("brass", "#D4A23E")
RUBBER = ("rubber", "#202226")
GLASS = ("glass", "#DCEEF4")
NEON = ("light", "#FF4E8A")

W, D, H = 880, 480, 1080


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            for sy in (-1, 1):
                caster = s3d.at(s3d.material(s3d.cylinder(f"caster_{sx}_{sy}", 64, 48), *RUBBER), x=sx * 380, y=sy * 180, z=0)
                post = s3d.at(s3d.material(s3d.cylinder(f"cart_post_{sx}_{sy}", 28, 960), *BRASS), x=sx * 380, y=sy * 180, z=48)
                parts.extend([caster, post])

    shelf_low = s3d.at(s3d.material(s3d.box("lower_glass_shelf", W, D, 24), *GLASS), z=220)
    shelf_mid = s3d.at(s3d.material(s3d.box("upper_glass_shelf", W, D, 24), *BRASS), z=620)
    handle = s3d.at(s3d.material(s3d.box("push_handle", 28, 360, 28), *BRASS), x=426, z=920)
    parts.extend([shelf_low, shelf_mid, handle])

    with s3d.facets(8):
        for i, (cx, cy, cz) in enumerate([(-120, 0, 644), (0, 0, 644), (120, 0, 644), (-60, 0, 724), (60, 0, 724), (0, 0, 804)]):
            coupe = s3d.at(s3d.material(s3d.cone(f"coupe_glass_{i}", 110, 90, d2=24), *GLASS), x=cx, y=cy, z=cz)
            parts.append(coupe)

    heart = s3d.at(s3d.material(s3d.box("neon_heart_accent", 120, 24, 120), *NEON), x=0, y=-220, z=820)
    parts.append(heart)

    return s3d.assembly("sd_champagne_tower_neon_coupe_bar_cart", *parts)
