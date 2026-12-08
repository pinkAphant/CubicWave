import sand3d as s3d

W = D = 160
BODY_H = 180
WALL = 16
CERAMIC = ("ceramic", "#FAF7F2")
ROOF = ("painted_metal", "#B82525")
GLOW = ("light", "#FFB84D")


def star_cutter(name, radius, depth):
    pts = []
    for i in range(10):
        import math
        a = math.radians(90 + i * 36)
        r = radius if i % 2 == 0 else radius * 0.45
        pts.append((round(r * math.cos(a)), round(r * math.sin(a))))
    return s3d.extrude(name, s3d.poly(pts), depth)


def build():
    parts = []
    base = s3d.at(s3d.material(s3d.box("cottage_hearth", 160, 160, 16), *CERAMIC), z=0)
    parts.append(base)
    for tag, x in (("left", -72), ("right", 72)):
        parts.append(s3d.at(s3d.material(s3d.box(f"{tag}_cottage_wall", 16, 160, 164), *CERAMIC), x=x, z=16))
    back = s3d.at(s3d.material(s3d.box("back_cottage_wall", 128, 16, 164), *CERAMIC), y=72, z=16)
    parts.append(back)
    front = s3d.at(s3d.material(s3d.box("front_cottage_wall", 128, 16, 164), *CERAMIC), y=-72, z=16)
    cutter = s3d.at(star_cutter("star_window_tool", 34, 24), y=-72, z=70, rx=90)
    parts.append(s3d.cut(front, cutter))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("flickering_tea_light_core", 58, 86), *GLOW), z=16))
        parts.append(s3d.at(s3d.material(s3d.cylinder("roof_ridge_cap", 18, 150), *ROOF), y=75, z=232, rx=90))
    for tag, sign in (("left", -1), ("right", 1)):
        roof = s3d.material(s3d.box(f"{tag}_red_shingle_roof", 90, 152, 14), *ROOF)
        parts.append(s3d.at(roof, x=sign * 35, z=190, ry=sign * 40))
    chimney = s3d.at(s3d.material(s3d.box("porcelain_chimney", 28, 30, 58), *CERAMIC), x=40, y=30, z=202)
    parts.append(chimney)
    return s3d.assembly("xmas_nutcracker_tea_light_house", *parts)
