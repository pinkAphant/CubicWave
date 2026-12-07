"""crt_tv_14in_portable — 380x380x360 mm chunky 14-inch portable CRT, screen at
-Y, tapered rear neck, rabbit-ear antennas, front RCA nubs, base z=0."""
import sand3d as s3d

PLASTIC = ("plastic", "#32353B")
GLASS = ("glass", "#1E252B")
CHROME = ("chrome", "#C8D0D8")
YEL = ("plastic", "#D4B63B")
WHT = ("plastic", "#ECECEC")
RED = ("plastic", "#C93A3A")


def build():
    parts = []
    body = s3d.box("crt_housing", 380, 320, 330)
    for i in range(3):
        body = s3d.cut(body, s3d.at(
            s3d.box(f"grille_slot_{i}", 240, 400, 8), y=0, z=48 + i * 14))
    body = s3d.cut(body, s3d.at(s3d.box("rear_core_hollow", 320, 240, 280),
                                y=60, z=20))
    body = s3d.at(body, y=0, z=0)
    parts.append(s3d.material(body, *PLASTIC))

    neck = s3d.at(s3d.box("rear_neck", 260, 100, 260), y=155, z=60)
    parts.append(s3d.material(neck, *PLASTIC))

    screen = s3d.at(s3d.chamfer(s3d.box("curved_screen", 290, 20, 220), 8),
                    y=-165, z=95)
    parts.append(s3d.material(screen, *GLASS))

    with s3d.facets(6):
        pwr = s3d.at(s3d.sphere("power_button", 22), x=70, y=-160, z=30)
        parts.append(s3d.material(pwr, *PLASTIC))
        with s3d.facets(8):
            for i, (m, x) in enumerate(((YEL, -70), (WHT, -30), (RED, 10))):
                jack = s3d.at(s3d.sphere(f"rca_jack_{i}", 20), x=x, y=-160, z=30)
                parts.append(s3d.material(jack, *m))

    with s3d.facets(8):
        ant = s3d.at(s3d.cylinder("antenna_r", 10, 37), x=-8, y=0, z=326,
                     rx=25, rz=90)
        parts.append(s3d.material(ant, *CHROME))
        ant2 = s3d.transform(s3d.copy(ant), mirror="x")
        parts.append(s3d.material(ant2, *CHROME))
    return s3d.assembly("crt_tv_14in_portable", *parts)
