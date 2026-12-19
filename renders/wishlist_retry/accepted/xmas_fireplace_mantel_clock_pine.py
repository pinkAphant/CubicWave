import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 380, 130, 240
OAK = ("oak", "#5c3a21")
BRASS = ("brass", "#d4a843")
FACE = ("ceramic", "#f4ead5")
PINE = ("plastic", "#215732")
BERRY = ("plastic", "#c92a2a")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.box("clock_plinth", 380, 130, 24), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.box("tambour_left", 24, 100, 150), *OAK), x=-166, z=24))
        parts.append(s3d.at(s3d.material(s3d.box("tambour_right", 24, 100, 150), *OAK), x=166, z=24))
        parts.append(s3d.at(s3d.material(s3d.box("tambour_top", 356, 100, 24), *OAK), z=174))
        parts.append(s3d.at(s3d.material(s3d.cylinder("brass_bezel", 140, 24), *BRASS), y=12, z=104, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("clock_face", 116, 12), *FACE), y=-8, z=104, rx=90))
        parts.append(s3d.at(s3d.material(s3d.box("hour_hand", 10, 10, 42), *OAK), y=-20, z=104))
        parts.append(s3d.at(s3d.material(s3d.box("minute_hand", 42, 10, 10), *OAK), x=21, y=-20, z=104))
        parts.append(s3d.at(s3d.material(s3d.box("cedar_swag", 220, 24, 24), *PINE), z=198))
        for x in (-110, 0, 110):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"holly_berry_{x}", 24), *BERRY), x=x, y=-12, z=216))
    return s3d.assembly("xmas_fireplace_mantel_clock_pine", *parts)
