"""Curved canoe-shaped walnut incense ash-catcher boat with angled burning stick."""
import sand3d as s3d

WALNUT = ("walnut", "#643F24")
BRASS = ("brass", "#D8AB4E")
PINE = ("pine", "#C99A63")
EMBER = ("light", "#FF5C28")

LENGTH = 250
WIDTH = 48
BOAT_H = 24


def build():
    parts = []
    # Canoe-shaped walnut boat profile (6-point low-poly)
    boat_prof = s3d.poly([
        (-125, 0),
        (-75, -24),
        (75, -24),
        (125, 0),
        (75, 24),
        (-75, 24),
    ])
    boat_solid = s3d.at(
        s3d.material(s3d.extrude("incense_boat_body", boat_prof, BOAT_H), *WALNUT),
        z=0,
    )
    # Carved center ash trough
    trough_cutter = s3d.at(
        s3d.box("ash_trough_cutter", 146, 20, 12),
        x=-10,
        z=12,
    )
    boat = s3d.cut(boat_solid, trough_cutter)
    parts.append(boat)

    # Brass inlay studs stepped +4 mm above deck
    for idx, ix in enumerate([-96, 74], start=1):
        inlay = s3d.at(
            s3d.material(s3d.box(f"brass_inlay_dot_{idx}", 10, 10, 10), *BRASS),
            x=ix,
            z=18,
        )
        parts.append(inlay)

    with s3d.facets(6):
        # Angled 10 mm dia pine incense stick rising at 25 deg
        stick = s3d.at(
            s3d.material(s3d.cylinder("incense_stick_pine", 10, 156), *PINE),
            x=92,
            z=18,
            ry=-65,
        )
        parts.append(stick)

        # Glowing ember tip reaching z=86
        ember = s3d.at(
            s3d.material(s3d.sphere("incense_ember_tip", 12), *EMBER),
            x=-50,
            z=74,
        )
        parts.append(ember)

    return s3d.assembly("decor_incense_burner_boat", *parts)
