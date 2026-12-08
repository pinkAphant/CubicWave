"""Wooden tabletop parrot playgym stand with rope ladder and stainless bowls."""
import sand3d as s3d

OAK = ("oak", "#B58352")
BARK = ("bark", "#7A4824")
RED = ("fabric", "#D42626")
YELLOW = ("fabric", "#FFCA3A")
CHROME = ("chrome", "#DCE2E8")

TRAY_W = 460
TRAY_D = 340
TRAY_H = 24


def build():
    parts = []
    # Oak tray base seated at z=0
    tray = s3d.at(s3d.material(s3d.box("oak_tray_base", TRAY_W, TRAY_D, TRAY_H), *OAK), z=0)
    parts.append(tray)

    # Twin bark uprights rising from tray base
    with s3d.facets(8):
        for side, ux in [("left", -165), ("right", 165)]:
            upright = s3d.at(
                s3d.material(s3d.cylinder(f"bark_upright_{side}", 34, 410), *BARK),
                x=ux,
                y=40,
                z=TRAY_H,
            )
            parts.append(upright)

        # Crossbar perch beam at z=434..464
        crossbar = s3d.at(
            s3d.material(s3d.cylinder("crossbar_perch", 32, 364), *BARK),
            x=-182,
            y=40,
            z=448,
            ry=90,
        )
        parts.append(crossbar)

        # Hanging rope ladder rungs
        for rz in (120, 210, 300):
            rung = s3d.at(
                s3d.material(s3d.cylinder(f"rope_rung_{rz}", 16, 110), *BARK),
                x=-55,
                y=-40,
                z=rz,
                ry=90,
            )
            parts.append(rung)

        # 2 chrome food/water cups on tray base
        for side, cx in [("left", -140), ("right", 140)]:
            cup = s3d.at(
                s3d.material(s3d.cylinder(f"chrome_cup_{side}", 76, 48), *CHROME),
                x=cx,
                y=-95,
                z=TRAY_H,
            )
            parts.append(cup)

    # Red and yellow chew toys on crossbar
    toy_red = s3d.at(s3d.material(s3d.box("chew_toy_red", 44, 44, 44), *RED), x=-90, y=40, z=404)
    toy_yel = s3d.at(s3d.material(s3d.box("chew_toy_yellow", 44, 44, 44), *YELLOW), x=90, y=40, z=404)
    parts.extend([toy_red, toy_yel])

    return s3d.assembly("pet_parrot_playgym_tabletop", *parts)
