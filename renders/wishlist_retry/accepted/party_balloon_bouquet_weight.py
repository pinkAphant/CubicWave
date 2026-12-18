import sand3d as s3d

WIDTH = 420
DEPTH = 420
HEIGHT = 1450
BRASS = ("brass", "#d4a843")
PINK = ("plastic", "#ec4899")
BLUE = ("plastic", "#38bdf8")
RIBBON = ("fabric", "#f5f0e6")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("fringed_table_weight", 420, 45), *BRASS), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("weight_crown", 220, 35), *BRASS), z=45))
        for i, (x, y, z, mat) in enumerate(((-105, 0, 1190, PINK), (105, 0, 1260, BLUE), (0, 0, 1320, BRASS), (-55, 55, 1120, BLUE), (60, -55, 1160, PINK))):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"foil_balloon_{i}", 260), *mat), x=x, y=y, z=z))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"balloon_ribbon_{i}", 12, z - 80), *RIBBON), x=x, y=y, z=80))
    star_profile = s3d.poly([(0, 130), (31, 40), (124, 40), (49, -18), (76, -108), (0, -52), (-76, -108), (-49, -18), (-124, 40), (-31, 40)])
    parts.append(s3d.at(s3d.material(s3d.extrude("foil_star_gold", star_profile, 20), *BRASS), x=0, y=-10, z=1320, rx=90))
    return s3d.assembly("party_balloon_bouquet_weight", *parts)
