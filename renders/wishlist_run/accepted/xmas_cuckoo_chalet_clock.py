"""Snow-covered Alpine holiday cuckoo clock with a real pendulum."""
import sand3d as s3d

WIDTH = 280
DEPTH = 180
HEIGHT = 420
OAK = ("oak", "#6B4226")
SNOW = ("snow", "#FAF7F2")
PINE = ("plastic", "#215732")
BRASS = ("brass", "#C99B45")
DARK = ("walnut", "#3B2418")
CLOCK = ("ceramic", "#F4EEDD")


def build():
    parts = []
    plinth = s3d.chamfer(s3d.material(s3d.box("oak_chalet_plinth", WIDTH, DEPTH, 24), *OAK), 4)
    parts.append(s3d.at(plinth, z=0))
    body = s3d.chamfer(s3d.material(s3d.box("oak_chalet_body", 240, 150, 220), *OAK), 6)
    parts.append(s3d.at(body, y=10, z=24))
    with s3d.facets(8):
        dial = s3d.material(s3d.cylinder("ceramic_clock_dial", 112, 12), *CLOCK)
        parts.append(s3d.at(dial, y=-65, z=150, rx=90))
        hour = s3d.material(s3d.box("hour_hand", 8, 8, 34), *DARK)
        minute = s3d.material(s3d.box("minute_hand", 8, 8, 48), *DARK)
        parts.extend([s3d.at(hour, y=-77, z=150), s3d.at(minute, y=-77, z=150, rz=90)])
        for x in (-72, 72):
            pine = s3d.material(s3d.cone("mini_pine_tree_trim", 48, 76, d2=8), *PINE)
            parts.append(s3d.at(pine, x=x, y=-78, z=24))
        for x in (-48, 48):
            weight = s3d.material(s3d.cone("brass_pinecone_weight", 34, 62, d2=12), *BRASS)
            parts.append(s3d.at(weight, x=x, y=-82, z=24))
        rod = s3d.material(s3d.cylinder("pendulum_rod", 10, 100), *BRASS)
        bob = s3d.material(s3d.sphere("pendulum_brass_bob", 42), *BRASS)
        pendulum = s3d.group("pendulum_link", rod, s3d.at(bob, z=-21))
        parts.append(s3d.at(pendulum, y=-82, z=24))
        s3d.joint("pendulum_swing", pendulum, on=s3d.bbox(body, "-Y-Z"), kind="revolute", axis="X", range=(-20, 20))
    roof = s3d.at(s3d.material(s3d.wedge("oak_gable_roof", 280, 180, 100, top=20), *OAK), z=244)
    snow = s3d.at(s3d.material(s3d.wedge("snow_roof_cap", 280, 180, 76, top=12), *SNOW), z=344)
    parts.extend([roof, snow])
    return s3d.assembly("xmas_cuckoo_chalet_clock", *parts)
