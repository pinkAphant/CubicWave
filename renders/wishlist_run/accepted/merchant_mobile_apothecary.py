"""Mobile Alchemist Apothecary Wagon 1480x2120x2140 mm seated at z=0: painted_metal spoked carriage with side-opening shutter counter, copper chimney pipe, and glowing lantern."""
import sand3d as s3d

W, D, H = 1480, 2120, 2140
GREEN = ("painted_metal", "#244c3c")
WOOD = ("oak", "#7a5230")
COPPER = ("copper", "#c8723a")
GLOW = ("light", "#58ffc8")
IRON = ("steel", "#3a3f45")


def build():
    parts = []
    with s3d.facets(10):
        for sx in (-1, 1):
            for sy in (-1, 1):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"wheel_{sx}_{sy}", 560, 90), *WOOD), x=sx * 620, y=sy * 620, z=280, ry=90))
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"hub_{sx}_{sy}", 140, 120), *IRON), x=sx * 620, y=sy * 620, z=280, ry=90))
        parts.append(s3d.at(s3d.material(s3d.box("wagon_body", 1200, 1700, 900), *GREEN), z=560))
        parts.append(s3d.at(s3d.material(s3d.box("counter_shelf", 1320, 300, 60), *WOOD), y=-920, z=960))
        parts.append(s3d.at(s3d.material(s3d.box("shutter_panel", 1160, 40, 420), *WOOD), y=-870, z=1020))
        parts.append(s3d.at(s3d.material(s3d.box("canopy_roof", 1360, 1900, 120), *GREEN), z=1460, rx=-4))
        parts.append(s3d.at(s3d.material(s3d.cylinder("chimney_pipe", 160, 560), *COPPER), x=420, y=500, z=1580))
        parts.append(s3d.at(s3d.material(s3d.sphere("lantern_glow", 220), *GLOW), x=-420, y=-700, z=1700))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_cap", 260, 60), *IRON), x=-420, y=-700, z=1810))
    return s3d.assembly("merchant_mobile_apothecary", *parts)
