"""Classic muscle-car quad-headlight grille with four recessed round headlamps."""
import sand3d as s3d

CHROME = ("chrome", "#CFD6DC")
LIGHT = ("light", "#FFF2C8")
DARK = ("painted_metal", "#1E2228")

WIDTH = 1580
DEPTH = 180
HEIGHT = 360


def build():
    parts = []
    # Dark recessed grille backing plate (1580 x 160 x 360 at y=+10)
    backing = s3d.at(
        s3d.material(s3d.box("grille_backing", WIDTH, 160, HEIGHT), *DARK),
        y=10,
        z=0,
    )
    parts.append(backing)

    # 5 horizontal chrome slats across center (x=-360..+360)
    for i in range(5):
        sz = 44 + i * 64
        slat = s3d.at(
            s3d.material(s3d.box(f"chrome_slat_{i}", 720, 20, 24), *CHROME),
            x=0,
            y=-78,
            z=sz,
        )
        parts.append(slat)

    # 4 recessed round headlamps (2 left at x=-620/-440, 2 right at x=+440/+620)
    with s3d.facets(12):
        for side, cx in [("left", -530), ("right", 530)]:
            for j, dx in enumerate([-90, 90]):
                lamp = s3d.at(
                    s3d.material(s3d.cylinder(f"headlamp_{side}_{j}", 156, 24), *LIGHT),
                    x=cx + dx,
                    y=-68,
                    z=180,
                    rx=90,
                )
                parts.append(lamp)

    return s3d.assembly("mod_quad_round_grille_clip", *parts)
