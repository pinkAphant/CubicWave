import sand3d as s3d

WHITE = ("painted_metal", "#faf7f2")
PINK = ("oak", "#f472b6")
BLUE = ("oak", "#38bdf8")
YELLOW = ("oak", "#fde047")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("post_stake", 48, 920), *WHITE))
        parts.append(s3d.at(s3d.material(s3d.sphere("post_cap", 80), *YELLOW), z=920))
    parts.append(s3d.at(s3d.material(s3d.box("pink_arrow", 420, 24, 76), *PINK), x=20, z=720))
    parts.append(s3d.at(s3d.material(s3d.box("blue_arrow", 380, 24, 76), *BLUE), x=-20, z=570))
    parts.append(s3d.at(s3d.material(s3d.box("yellow_arrow", 340, 24, 76), *YELLOW), x=40, z=420))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("bunny_plaque", 120), *WHITE), x=100, y=-20, z=250))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bunny_ear_l", 28, 100), *WHITE), x=75, y=-20, z=350))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bunny_ear_r", 28, 100), *WHITE), x=125, y=-20, z=350))
    return s3d.assembly("easter_egg_hunt_sign_arrow", *parts)
