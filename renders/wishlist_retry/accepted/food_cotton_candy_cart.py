"""Pastel pink carnival cotton candy spinner cart with dome shield (860x580x1280mm)."""
import sand3d as s3d

PINK = ("painted_metal", "#F28AB2")
WHITE = ("painted_metal", "#F4F4F0")
ALU = ("aluminium", "#DCE2E8")
GLASS = ("glass", "#E0F2F6")
RUBBER = ("rubber", "#22252A")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-320, 320):
            for sy in (-210, 210):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"wheel_{sx}_{sy}", 160, 48), *RUBBER), x=sx, y=sy, z=80, rx=90))
        parts.append(s3d.at(s3d.material(s3d.box("cart_body", 820, 540, 620), *PINK), z=160))
        parts.append(s3d.at(s3d.material(s3d.box("counter_top", 860, 580, 44), *WHITE), z=780))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spinner_bowl", 260, 220), *ALU), x=-220, z=824))
        parts.append(s3d.at(s3d.material(s3d.dome("glass_dome", 280, 260), *GLASS), x=-220, z=1020))
        parts.append(s3d.at(s3d.material(s3d.cylinder("canopy_post_l", 36, 420), *CHROME), x=-360, y=220, z=824))
        parts.append(s3d.at(s3d.material(s3d.cylinder("canopy_post_r", 36, 420), *CHROME), x=360, y=220, z=824))
        parts.append(s3d.at(s3d.material(s3d.box("canopy_roof", 860, 580, 44), *PINK), z=1236))
    return s3d.assembly("food_cotton_candy_cart", *parts)
