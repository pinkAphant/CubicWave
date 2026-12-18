import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 240, 140, 310
CERAMIC = ("ceramic", "#181a1e")
BRASS = ("brass", "#d4a843")
ORANGE = ("plastic", "#f97316")
PURPLE = ("plastic", "#6b21a8")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.at(s3d.extrude("boot_foot", s3d.ellipse(240, 140), 48), x=0, y=0, z=0), *CERAMIC))
        parts.append(s3d.material(s3d.at(s3d.extrude("boot_heel", s3d.ellipse(105, 110), 112), x=0, y=25, z=48), *CERAMIC))
        parts.append(s3d.material(s3d.at(s3d.extrude("boot_cuff", s3d.ellipse(112, 118), 150), x=0, y=25, z=160), *CERAMIC))
        parts.append(s3d.material(s3d.at(s3d.box("boot_buckle", 42, 12, 34), x=0, y=-30, z=120), *BRASS))
        parts.append(s3d.material(s3d.at(s3d.sphere("marigold_1", 58), x=-25, y=10, z=252), *ORANGE))
        parts.append(s3d.material(s3d.at(s3d.sphere("marigold_2", 52), x=28, y=20, z=240), *ORANGE))
        parts.append(s3d.material(s3d.at(s3d.sphere("marigold_3", 48), x=0, y=-20, z=262), *ORANGE))
        parts.append(s3d.material(s3d.at(s3d.sphere("purple_foliage_1", 48), x=-30, y=25, z=220), *PURPLE))
        parts.append(s3d.material(s3d.at(s3d.sphere("purple_foliage_2", 42), x=30, y=-15, z=225), *PURPLE))
    return s3d.assembly("hallow_witch_boot_planter", *parts)
