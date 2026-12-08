"""Stylized low-poly plexiglass-window dunk tank with hinged oak seat and bullseye target."""
import sand3d as s3d

BLUE = ("painted_metal", "#2668A8")
GLASS = ("glass", "#8ECAE6")
WATER = ("water", "#40A4D8")
OAK = ("oak", "#C49052")
STEEL = ("steel", "#343A40")
RED = ("painted_metal", "#D62828")
WHITE = ("painted_metal", "#F8F9FA")


def build():
    parts = []
    with s3d.facets(12):
        vat_outer = s3d.at(s3d.cylinder("vat_outer", 1650, 1100), z=0)
        vat_cut = s3d.at(s3d.cylinder("vat_cut", 1510, 1020), z=90)
        vat = s3d.material(s3d.cut(vat_outer, vat_cut), *BLUE)
        water = s3d.at(s3d.material(s3d.cylinder("water_fill", 1490, 860), *WATER), z=90)
        parts.extend([vat, water])

    # Front plexiglass viewing pane seated on vat rim
    pane = s3d.at(s3d.material(s3d.box("front_plexi_pane", 620, 24, 420), *GLASS), y=-825, z=680)
    parts.append(pane)

    # Hinged oak dunk seat on rear rim
    seat_post = s3d.at(s3d.material(s3d.box("seat_post", 80, 80, 420), *STEEL), y=760, z=1100)
    seat_arm = s3d.at(s3d.material(s3d.box("oak_seat_arm", 420, 480, 44), *OAK), y=560, z=1480)
    parts.extend([seat_post, seat_arm])

    # Bullseye target arm on side pole
    pole = s3d.at(s3d.material(s3d.box("target_pole", 60, 60, 1350), *STEEL), x=880, y=0, z=0)
    with s3d.facets(8):
        target_disc = s3d.at(
            s3d.material(s3d.cylinder("bullseye_disc", 360, 40), *WHITE),
            x=880, y=0, z=1350, ry=90,
        )
        target_bull = s3d.at(
            s3d.material(s3d.cylinder("bullseye_center", 140, 56), *RED),
            x=872, y=0, z=1460, ry=90,
        )
        parts.extend([pole, target_disc, target_bull])

    return s3d.assembly("ev_dunk_tank_plexiglass_window", *parts)
