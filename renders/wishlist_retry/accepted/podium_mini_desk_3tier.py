import sand3d as s3d

OAK = ("oak", "#B88A56")
BRASS = ("brass", "#D6B04A")
CHROME = ("chrome", "#D4DAE0")
COPPER = ("copper", "#C87A48")


def build():
    parts = []
    tiers = [("first", -52, 56, 32, BRASS), ("second", 0, 56, 56, CHROME), ("third", 52, 56, 40, COPPER)]
    for name, x, w, h, mat in tiers:
        parts.append(s3d.material(s3d.at(s3d.box(f"{name}_base", w, 64, h - 10), x=x, z=0), *OAK))
        parts.append(s3d.material(s3d.at(s3d.box(f"{name}_plaque", w - 8, 10, 10), x=x, y=-27, z=h - 10), *mat))
    return s3d.assembly("podium_mini_desk_3tier", *parts)
