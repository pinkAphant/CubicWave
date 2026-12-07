"""Traditional rolled-arm 2-seat fabric loveseat, front at -Y (1520x860x860 mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#52341F")
FABRIC = ("fabric", "#879484")
FABRIC2 = ("fabric", "#96A393")


def build():
    parts = []
    # Four tapered walnut feet
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-650, -330), (650, -330), (-650, 330), (650, 330))):
            foot = s3d.material(s3d.cylinder("walnut_foot_%d" % i, 55, 110), *WALNUT)
            foot = s3d.at(foot, x=lx, y=ly, z=0)
            parts.append(foot)
    # Upholstered box deck at z=110
    deck = s3d.at(s3d.material(s3d.box("upholstered_deck", 1440, 860, 170), *FABRIC), z=110)
    deck = s3d.chamfer(deck, 25)
    parts.append(deck)
    # Twin cylindrical rolled arms with dome caps
    with s3d.facets(10):
        for i, lx in enumerate((-675, 675)):
            arm = s3d.material(s3d.cylinder("rolled_arm_%d" % i, 170, 520), *FABRIC)
            arm = s3d.at(arm, x=lx, y=-10, z=114)
            parts.append(arm)
            cap = s3d.material(s3d.cylinder("arm_roll_cap_%d" % i, 165, 60), *FABRIC)
            cap = s3d.at(cap, x=lx, y=-10, z=626)
            parts.append(cap)
    # Straight back panel
    back = s3d.material(s3d.box("back_panel", 1180, 170, 580), *FABRIC)
    back = s3d.at(back, y=330, z=280)
    back = s3d.chamfer(back, 25)
    parts.append(back)
    # Two chamfered seat cushions
    for i, lx in enumerate((-300, 300)):
        cush = s3d.material(s3d.box("seat_cushion_%d" % i, 580, 650, 150), *FABRIC2)
        cush = s3d.at(cush, x=lx, y=-60, z=276)
        cush = s3d.chamfer(cush, 40)
        parts.append(cush)
    # Two loose lofted back cushions
    for i, lx in enumerate((-300, 300)):
        bc = s3d.loft("loose_back_cushion_%d" % i,
                      s3d.at(s3d.rect(560, 60), z=0),
                      s3d.at(s3d.rect(520, 100), z=80),
                      s3d.at(s3d.rect(560, 60), z=330))
        bc = s3d.material(bc, *FABRIC2)
        bc = s3d.at(bc, x=lx, y=250, z=440)
        parts.append(bc)
    return s3d.assembly("loveseat_roll_arm_fabric", *parts)
