"""Roadside giant frosted-donut pole sign with sprinkles."""
import sand3d as s3d

STEEL = ("steel", "#cfd6dc")
DOUGH = ("plastic", "#c88a48")
FROSTING = ("plastic", "#f28ab8")
SPRINKLE = ("plastic", "#48c4c8")

POLE_H = 1800
DONUT_D = 1060
DONUT_T = 220


def build():
    parts = []
    with s3d.facets(12):
        base = s3d.at(s3d.material(s3d.cylinder("sign_base", 320, 60), *STEEL), z=0)
        pole = s3d.at(s3d.material(s3d.cylinder("sign_pole", 90, POLE_H), *STEEL), z=60)
        parts.extend([base, pole])

    # Giant donut standing upright (rx=90 centers Z at z=2330)
    with s3d.facets(14):
        donut = s3d.at(
            s3d.material(s3d.torus("giant_donut", DONUT_D, DONUT_T), *DOUGH),
            z=2330,
            rx=90,
        )
        frosting = s3d.at(
            s3d.material(s3d.torus("donut_frosting", DONUT_D, DONUT_T - 40), *FROSTING),
            z=2360,
            rx=90,
        )
        parts.extend([donut, frosting])

    # Sprinkles embedded into the frosting surface
    for i in range(8):
        import math
        ang = math.radians(i * 45)
        sx = int(round((DONUT_D // 2) * math.cos(ang)))
        sz = 2330 + int(round((DONUT_D // 2) * math.sin(ang)))
        spr = s3d.at(
            s3d.material(s3d.box(f"sprinkle_{i}", 24, 24, 60), *SPRINKLE),
            x=sx,
            y=-120,
            z=sz - 30,
            ry=i * 30,
        )
        parts.append(spr)

    return s3d.assembly("roadside_diner_giant_donut_sign", *parts)
