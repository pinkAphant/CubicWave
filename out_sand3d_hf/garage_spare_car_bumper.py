"""Salvage front sedan bumper fascia with radiator grille, chrome strip, and fog pockets."""
import sand3d as s3d

CHARCOAL = ("plastic", "#2C3036")
CHROME = ("chrome", "#D4DCE0")
AMBER = ("light", "#F2A832")


def build():
    parts = []
    # Wrap-around C-profile bumper shell (1740 x 440 x 420 mm)
    c_prof = s3d.poly([
        (-870, 220),
        (-820, -140),
        (-560, -220),
        (560, -220),
        (820, -140),
        (870, 220),
        (780, 220),
        (740, -90),
        (520, -150),
        (-520, -150),
        (-740, -90),
        (-780, 220),
    ])
    bumper_shell = s3d.at(
        s3d.material(s3d.extrude("bumper_fascia_shell", c_prof, 420), *CHARCOAL),
        z=0,
    )
    parts.append(bumper_shell)

    # Chrome top rub strip (protruding 4 mm forward from y=-220)
    rub_strip = s3d.at(
        s3d.material(s3d.box("bumper_chrome_strip", 1040, 24, 28), *CHROME),
        y=-212,
        z=360,
    )
    # Central lower radiator intake grille slats
    for i in range(3):
        slat = s3d.at(
            s3d.material(s3d.box(f"bumper_grille_slat_{i + 1}", 660, 24, 24), *CHARCOAL),
            y=-212,
            z=64 + i * 52,
        )
        parts.append(slat)

    # License-plate plinth
    plate_plinth = s3d.at(
        s3d.material(s3d.box("bumper_plate_plinth", 320, 20, 140), *CHARCOAL),
        y=-214,
        z=210,
    )
    parts.extend([rub_strip, plate_plinth])

    # Twin amber fog-light pockets
    for side, sx in [("left", -560), ("right", 560)]:
        fog = s3d.at(
            s3d.material(s3d.box(f"bumper_fog_light_{side}", 120, 24, 70), *AMBER),
            x=sx,
            y=-190,
            z=90,
        )
        parts.append(fog)

    return s3d.assembly("garage_spare_car_bumper", *parts)
