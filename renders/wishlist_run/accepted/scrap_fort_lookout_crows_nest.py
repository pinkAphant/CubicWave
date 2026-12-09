"""Telephone-pole scrap crow's nest with outrigger struts and climbing rungs."""
import sand3d as s3d

OAK = ("oak", "#6E5034")
STEEL = ("steel", "#5C4030")
PINE = ("pine", "#8C6E4B")


def build():
    parts = []
    # Central 260 mm oak utility pole (z=0..3200)
    with s3d.facets(12):
        pole = s3d.at(s3d.material(s3d.cylinder("utility_pole", 260, 3200), *OAK), z=0)
        parts.append(pole)

    # Four steel outrigger struts supporting hexagonal platform at z=2250
    for i, (sx, sy) in enumerate(((1, 0), (-1, 0), (0, 1), (0, -1))):
        strut = s3d.at(
            s3d.material(s3d.box(f"outrigger_strut_{i}", 620, 48, 48), *STEEL),
            x=sx * 300,
            y=sy * 300,
            z=2180,
            ry=-sy * 38,
        )
        parts.append(strut)

    # Hexagonal pine platform at z=2250 (top at 2300)
    with s3d.facets(6):
        platform = s3d.at(
            s3d.material(s3d.cylinder("crow_nest_platform", 1500, 50), *PINE),
            z=2250,
        )
        parts.append(platform)

    # Sheet-metal shield panels around platform perimeter (z=2300..2720)
    for i, (sx, sy, rx, ry) in enumerate(
        ((0, 620, 0, 0), (0, -620, 0, 0), (620, 0, 0, 90), (-620, 0, 0, 90))
    ):
        shield = s3d.at(
            s3d.material(s3d.box(f"shield_panel_{i}", 560, 24, 420), *STEEL),
            x=sx,
            y=sy,
            z=2300,
            rx=rx,
            ry=ry,
        )
        parts.append(shield)

    # Climbing rungs on -Y face of pole (z=200..2100)
    for i in range(8):
        rung = s3d.at(
            s3d.material(s3d.box(f"climbing_rung_{i}", 180, 36, 28), *OAK),
            x=0,
            y=-140,
            z=220 + i * 260,
        )
        parts.append(rung)

    return s3d.assembly("scrap_fort_lookout_crows_nest", *parts)
