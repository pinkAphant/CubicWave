"""Midsummer floral crown parade float with arched birch wreath (2500x1200x2150 mm)."""
import sand3d as s3d

PINE = ("pine", "#B88F58")
BIRCH = ("birch", "#EAE4D8")
DAISY = ("ceramic", "#F7F5F0")
GOLD = ("brass", "#D9AC3C")
RIBBON = ("fabric", "#C94F7C")
WHEEL = ("oak", "#6E4A2B")


def build():
    parts = []
    # Four oak wheels seated at z=0
    with s3d.facets(12):
        for sx in (-1, 1):
            for sy in (-1, 1):
                wh = s3d.at(s3d.cylinder("wagon_wheel", 420, 90), x=sx * 1080, y=sy * 555, z=210, rx=90)
                parts.append(s3d.material(wh, *WHEEL))

    # Pine wagon bed (z=420..820)
    bed = s3d.at(s3d.box("wagon_bed", 2500, 1200, 400), z=420)
    parts.append(s3d.material(bed, *PINE))

    # Arched birch wreath frame (z=820..2150)
    for sx in (-1, 1):
        post = s3d.at(s3d.box("wreath_post", 110, 110, 1330), x=sx * 1050, z=820)
        parts.append(s3d.material(post, *BIRCH))
    arch = s3d.at(s3d.box("wreath_arch", 2210, 110, 110), z=2040)
    parts.append(s3d.material(arch, *BIRCH))

    # Daisy blossoms along the arch
    with s3d.facets(8):
        for dx in range(-900, 901, 300):
            fl = s3d.at(s3d.sphere("daisy_bloom", 180), x=dx, y=-60, z=2040)
            parts.append(s3d.material(fl, *DAISY))
            ctr = s3d.at(s3d.sphere("daisy_center", 80), x=dx, y=-130, z=2090)
            parts.append(s3d.material(ctr, *GOLD))

    # Pink ribbons draping from the arch
    for rx in (-750, -250, 250, 750):
        rib = s3d.at(s3d.box("ribbon_drape", 60, 20, 420), x=rx, y=-60, z=1620)
        parts.append(s3d.material(rib, *RIBBON))

    return s3d.assembly("wf_euro_flower_crown_float", *parts)
