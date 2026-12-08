"""Spring garden bench with ceramic gnome seated at z=0 (1180x480x780mm)."""
import sand3d as s3d

MINT = ("painted_metal", "#A8E4CC")
RED = ("ceramic", "#E64838")
SKIN = ("ceramic", "#F0C8A0")
WHITE = ("ceramic", "#F4F4F0")


def build():
    parts = []
    # Mint-green slatted bench (1180x480x440)
    for sx in (-520, 520):
        for sy in (-170, 170):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 44, 44, 400), *MINT), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("seat", 1180, 480, 44), *MINT), z=400))
    parts.append(s3d.at(s3d.material(s3d.box("backrest", 1180, 40, 340), *MINT), y=220, z=440))
    # Ceramic garden gnome seated on left end
    parts.append(s3d.at(s3d.material(s3d.box("gnome_body", 180, 160, 200), *RED), x=-340, z=444))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("gnome_beard", 120), *WHITE), x=-340, y=-50, z=520))
        parts.append(s3d.at(s3d.material(s3d.sphere("gnome_head", 110), *SKIN), x=-340, z=620))
        parts.append(s3d.at(s3d.material(s3d.cone("gnome_hat", 130, 180, d2=16), *RED), x=-340, z=660))
    return s3d.assembly("sd_spring_tea_cart_gnome_garden_bench", *parts)
