"""Low oak media console TV stand 1500x460x520mm.

Front at -Y, floor z=0, flat top z=520. Four splayed oak feet
(45x45x110, oak #A67B4C); panel carcass z=110..520 with 3 bays: center
open console bay (540 wide, fixed shelf z=295..311 with rear cable cutout),
left/right closed bays. Two inset slatted oak doors with brass knobs hinge
outward via joints door_l (axis -Z, 0..100) and door_r (axis +Z, 0..100).
"""
import sand3d as s3d

OAK = ("oak", "#A67B4C")
BRASS = ("brass", "#C99B3C")


def _slat_door(name, knob_x):
    """Inset slatted oak door 420x380x18 with brass knob on middle slat."""
    stile_l = s3d.material(
        s3d.at(s3d.box(name + "_stile_l", 16, 22, 380), x=-202, z=0), *OAK)
    stile_r = s3d.material(
        s3d.at(s3d.box(name + "_stile_r", 16, 22, 380), x=202, z=0), *OAK)
    rail_b = s3d.material(
        s3d.at(s3d.box(name + "_rail_b", 400, 18, 16), z=0), *OAK)
    rail_t = s3d.material(
        s3d.at(s3d.box(name + "_rail_t", 400, 18, 16), z=364), *OAK)
    children = [stile_l, stile_r, rail_b, rail_t]
    for j in range(5):
        sz = 24 + j * 70
        children.append(s3d.material(
            s3d.at(s3d.box(name + "_slat_%d" % j, 400, 12, 40), z=sz), *OAK))
    children.append(s3d.material(
        s3d.at(s3d.cylinder(name + "_knob", 26, 40), x=knob_x, y=0, z=190),
        *BRASS))
    return s3d.group(name, *children)


def build():
    parts = []
    # four splayed oak feet 45x45x110
    for i, (fx, fy) in enumerate(((-680, -170), (680, -170),
                                  (-680, 170), (680, 170))):
        foot = s3d.at(s3d.box("splay_foot_%d" % i, 45, 45, 110), z=0)
        foot = s3d.at(foot, x=fx, y=fy, rx=3 if fy < 0 else -3,
                      ry=-3 if fx < 0 else 3)
        parts.append(s3d.material(foot, *OAK))
    # carcass panels (top z=500..520, bottom z=110..130)
    parts.append(s3d.material(
        s3d.at(s3d.box("carcass_top", 1500, 460, 20), z=500), *OAK))
    parts.append(s3d.material(
        s3d.at(s3d.box("carcass_bottom", 1500, 460, 20), z=110), *OAK))
    for i, sx in enumerate((-730, 730)):
        parts.append(s3d.material(
            s3d.at(s3d.box("carcass_side_%d" % i, 20, 448, 390), x=sx, z=120),
            *OAK))
    parts.append(s3d.material(
        s3d.at(s3d.box("carcass_back", 1460, 18, 390), y=211, z=120), *OAK))
    # bay dividers at x=+/-280 (center bay 540 wide)
    for i, dx in enumerate((-280, 280)):
        parts.append(s3d.material(
            s3d.at(s3d.box("bay_divider_%d" % i, 20, 408, 390), x=dx, z=120),
            *OAK))
    # center fixed shelf z=295..311 with rear cable cutout
    shelf = s3d.material(
        s3d.at(s3d.box("console_shelf", 520, 408, 16), z=295), *OAK)
    cable = s3d.at(s3d.box("cable_cutout_tool", 120, 90, 20), y=170, z=294)
    parts.append(s3d.cut(shelf, cable))
    # two inset slatted doors (closed pose), recessed behind the front face
    door_l = s3d.at(_slat_door("door_l", -160), x=-495, y=-217, z=130)
    s3d.joint("door_l", door_l, on=s3d.bbox(parts[2], "-X-Z"),
              kind="revolute", axis="-Z", range=(0, 100))
    door_r = s3d.at(_slat_door("door_r", 160), x=495, y=-217, z=130)
    s3d.joint("door_r", door_r, on=s3d.bbox(parts[3], "+X-Z"),
              kind="revolute", axis="Z", range=(0, 100))
    parts.append(door_l)
    parts.append(door_r)
    return s3d.assembly("tv_stand_low_oak_doors", *parts)
