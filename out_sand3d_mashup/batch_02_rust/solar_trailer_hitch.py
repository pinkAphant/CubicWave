"""Mobile wheeled solar generator cart with tow tongue and inverter box 1740x1140x1340 mm."""
import sand3d as s3d

STEEL = ("painted_metal", "#5C6858")
WHEEL = ("rubber", "#242629")
FRAME = ("aluminium", "#A6AEB6")
CELL = ("glass", "#1D345A")
INV = ("painted_metal", "#A83B2C")


def build():
    parts = []
    with s3d.facets(12):
        for sx in (-720, 720):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"wheel_{sx}", 340, 110), *WHEEL), x=sx, y=0, z=170, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("axle", 1560, 70, 70), *STEEL), z=140))
    parts.append(s3d.at(s3d.material(s3d.box("cart_deck", 1360, 920, 80), *STEEL), z=210))
    parts.append(s3d.at(s3d.material(s3d.box("tow_bar", 90, 540, 60), *STEEL), y=-680, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("inverter_box", 460, 380, 380), *INV), x=-320, z=290))
    parts.append(s3d.at(s3d.material(s3d.box("mast_post", 90, 90, 640), *STEEL), x=180, z=290))
    parts.append(s3d.at(s3d.material(s3d.box("solar_frame", 1580, 980, 56), *FRAME), z=940, rx=-22))
    parts.append(s3d.at(s3d.material(s3d.box("solar_cells", 1500, 900, 20), *CELL), z=988, rx=-22))
    return s3d.assembly("solar_trailer_hitch", *parts)
