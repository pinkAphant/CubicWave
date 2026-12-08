"""Tabletop lapidary rock trim saw with diamond blade and splash hood."""
import sand3d as s3d

BLUE = ("painted_metal", "#2A68C8")
CHROME = ("chrome", "#DCE2E8")
GLASS = ("glass", "#E6F4FA")
ROCK = ("rock", "#8C6482")


def build():
    parts = []
    # Painted metal tray base seated at z=0
    tray = s3d.at(s3d.material(s3d.box("saw_tray", 320, 260, 24), *BLUE), z=0)
    parts.append(tray)

    # Chrome circular blade rising from rear motor housing
    with s3d.facets(12):
        blade = s3d.at(
            s3d.material(s3d.cylinder("diamond_blade", 140, 12), *CHROME),
            x=0,
            y=60,
            z=110,
            rx=90,
        )
        parts.append(blade)

    motor = s3d.at(s3d.material(s3d.box("blade_motor", 64, 110, 110), *BLUE), x=0, y=75, z=24)
    parts.append(motor)

    # Glass splash shield hood
    shield = s3d.at(s3d.material(s3d.box("splash_shield", 180, 12, 140), *GLASS), x=0, y=-20, z=24)
    parts.append(shield)

    # Rock geode half resting on tray
    with s3d.facets(8):
        geode = s3d.at(
            s3d.material(s3d.cylinder("geode_half", 72, 36), *ROCK),
            x=-90,
            y=-60,
            z=24,
        )
        parts.append(geode)

    return s3d.assembly("hobby_lapidary_trim_saw", *parts)
