"""Hearth Fire Spit-Roast Rack 1360x680x1140 mm seated at z=0: twin steel A-frame andirons over glowing logs supporting a turned spit rod with roast (s3d.facets(8))."""
import sand3d as s3d

STEEL = ("steel", "#2e3238")
EMBER = ("light", "#ff5818")
BARK = ("bark", "#4a3320")
MEAT = ("leather", "#8a4a26")


def build():
    parts = []
    for sx in (-520, 520):
        parts.append(s3d.at(s3d.material(s3d.box(f"andiron_foot_{sx}", 60, 620, 40), *STEEL), x=sx, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"andiron_post_{sx}", 44, 44, 560), *STEEL), x=sx, z=40))
        parts.append(s3d.at(s3d.material(s3d.box(f"andiron_arm_{sx}", 36, 560, 36), *STEEL), x=sx, z=560))
    with s3d.facets(8):
        for i, ly in enumerate((-120, 0, 120)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"hearth_log_{i}", 110, 900), *BARK), x=-450, y=ly, z=120, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spit_rod", 30, 1360), *STEEL), x=-680, z=620, ry=90))
        parts.append(s3d.at(s3d.material(s3d.sphere("roast_body", 260), *MEAT), x=-60, z=490))
        parts.append(s3d.at(s3d.material(s3d.sphere("roast_bone", 90), *MEAT), x=140, z=600))
    parts.append(s3d.at(s3d.material(s3d.box("ember_bed", 900, 420, 60), *EMBER), z=40))
    return s3d.assembly("tavern_hearth_spit_roast", *parts)
