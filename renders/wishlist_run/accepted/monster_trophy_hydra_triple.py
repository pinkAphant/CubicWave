"""Hydra Triple-Skull Trophy 1080x640x1260 mm seated at z=0: heavy rock monument plinth mounting three diverging bone serpentine skulls on iron neck armatures."""
import sand3d as s3d

ROCK = ("rock", "#3C4044")
BONE = ("plastic", "#D8D2C0")
IRON = ("steel", "#3A3F45")
EYE = ("light", "#FF5A2A")


def _skull(name, x, y, z, yaw, scale=1.0):
    parts = []
    with s3d.facets(8):
        cranium = s3d.at(s3d.sphere(f"{name}_cranium", int(220 * scale)), z=0)
        jaw = s3d.at(s3d.box(f"{name}_jaw", int(150 * scale), int(260 * scale), int(90 * scale)),
                     y=int(110 * scale), z=int(20 * scale))
        snout = s3d.at(s3d.wedge(f"{name}_snout", int(140 * scale), int(200 * scale), int(110 * scale),
                                 top=int(60 * scale)), y=int(190 * scale), z=int(60 * scale))
        parts += [s3d.material(cranium, *BONE), s3d.material(jaw, *BONE), s3d.material(snout, *BONE)]
        for sx in (-1, 1):
            eye = s3d.at(s3d.sphere(f"{name}_eye_{'l' if sx < 0 else 'r'}", int(44 * scale)),
                         x=sx * int(62 * scale), y=int(90 * scale), z=int(120 * scale))
            parts.append(s3d.material(eye, *EYE))
            horn = s3d.at(s3d.cone(f"{name}_horn_{'l' if sx < 0 else 'r'}", int(60 * scale), int(160 * scale), d2=int(16 * scale)),
                          x=sx * int(80 * scale), y=int(-40 * scale), z=int(140 * scale), ry=sx * 25)
            parts.append(s3d.material(horn, *BONE))
    grp = s3d.group(f"{name}_group", *parts)
    return s3d.at(grp, x=x, y=y, z=z, rz=yaw)


def build():
    parts = []
    # stepped rock monument plinth
    plinth = s3d.at(s3d.box("monument_plinth", 640, 640, 220), z=0)
    cap = s3d.at(s3d.box("monument_cap", 520, 520, 120), z=220)
    parts += [s3d.material(plinth, *ROCK), s3d.material(cap, *ROCK)]

    # central skull on tall iron neck
    with s3d.facets(8):
        neck = s3d.at(s3d.cylinder("neck_center", 90, 700), z=340)
        parts.append(s3d.material(neck, *IRON))
    parts.append(_skull("skull_center", 0, 0, 1000, 0, scale=1.15))

    # flanking skulls on diverging iron arms
    for sx, tag in ((-1, "l"), (1, "r")):
        with s3d.facets(8):
            arm = s3d.at(s3d.cylinder(f"neck_arm_{tag}", 70, 560), x=sx * 120, z=340, ry=-sx * 30)
            parts.append(s3d.material(arm, *IRON))
        parts.append(_skull(f"skull_{tag}", sx * 380, 40, 760, sx * 35, scale=0.9))

    return s3d.assembly("monster_trophy_hydra_triple", *parts)
