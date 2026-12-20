"""Telephone-pole scrap crow's nest lookout with outrigger struts and climbing rungs."""
import sand3d as s3d

OAK = ("oak", "#6E5034")
STEEL = ("steel", "#5C4030")
PINE = ("pine", "#8C6E4B")


def build():
    parts = []
    # Central 260 mm oak utility pole (z=0..3200)
    with s3d.facets(12):
        pole = s3d.at(s3d.material(s3d.cylinder("utility_pole", 260, 3200), *OAK), x=0, y=0, z=0)
        parts.append(pole)

    # Four steel outrigger struts connecting pole to hexagonal platform at z=2250
    for i, (sx, sy, rx, ry) in enumerate([
        (520, 0, 0, -38),
        (-520, 0, 0, 38),
        (0, 520, 38, 0),
        (0, -520, -38, 0),
    ]):
        strut = s3d.at(
            s3d.material(s3d.box(f"outrigger_strut_{i}", 44, 44, 620), *STEEL),
            x=sx, y=sy, z=1720, rx=rx, ry=ry,
        )
        parts.append(strut)

    # Hexagonal pine platform at z=2250 (top at 2310)
    with s3d.facets(6):
        deck = s3d.at(s3d.material(s3d.cylinder("crow_nest_deck", 1500, 60), *PINE), x=0, y=0, z=2250)
        parts.append(deck)

    # Six sheet-metal shield panels around platform perimeter (z=2310..2720)
    for i in range(6):
        import math
        ang = i * 60
        rad = math.radians(ang)
        px = round(640 * math.cos(rad))
        py = round(640 * math.sin(rad))
        shield = s3d.at(
            s3d.material(s3d.box(f"shield_panel_{i}", 420, 24, 410), *STEEL),
            x=px, y=py, z=2310, rz=ang + 90,
        )
        parts.append(shield)

    # Climbing rungs on -Y face of pole (z=240..2160)
    for i in range(8):
        rz = 240 + i * 270
        rung = s3d.at(
            s3d.material(s3d.box(f"climbing_rung_{i}", 180, 36, 28), *OAK),
            x=0, y=-140, z=rz,
        )
        parts.append(rung)

    return s3d.assembly("scrap_fort_lookout_crows_nest", *parts)
