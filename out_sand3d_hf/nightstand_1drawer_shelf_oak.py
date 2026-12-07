"""Oak nightstand with sliding top drawer and open lower book cubby."""
import sand3d as s3d

WIDTH = 520
DEPTH = 440
HEIGHT = 600
OAK = ("oak", "#A47646")
BRASS = ("brass", "#C99B3C")


def _leg(name, sx, sy):
    bottom = s3d.at(s3d.rect(42, 42), x=sx * 218, y=sy * 168, z=0)
    top = s3d.at(s3d.rect(42, 42), x=sx * 232, y=sy * 182, z=130)
    return s3d.material(s3d.loft(name, bottom, top), *OAK)


def _drawer():
    parts = [
        s3d.at(s3d.material(s3d.box("drawer_front", 500, 20, 160), *OAK), y=-190, z=415),
        s3d.at(s3d.material(s3d.box("drawer_back", 462, 14, 118), *OAK), y=183, z=439),
        s3d.at(s3d.material(s3d.box("drawer_bottom", 434, 380, 14), *OAK), y=-3, z=425),
    ]
    for sx, tag in ((-1, "left"), (1, "right")):
        parts.append(s3d.at(s3d.material(
            s3d.box(f"drawer_side_{tag}", 14, 380, 118), *OAK), x=sx * 224, y=-3, z=439))
    with s3d.facets(12):
        knob = s3d.material(s3d.sphere("drawer_brass_knob", 30), *BRASS)
    parts.append(s3d.at(knob, y=-205, z=495))
    return s3d.group("drawer_top", *parts)


def build():
    parts = []
    for sx, tx in ((-1, "left"), (1, "right")):
        for sy, ty in ((-1, "front"), (1, "back")):
            parts.append(_leg(f"splayed_leg_{tx}_{ty}", sx, sy))

    for sx, tag in ((-1, "left"), (1, "right")):
        side = s3d.material(s3d.box(f"carcass_side_{tag}", 25, 420, 445), *OAK)
        parts.append(s3d.at(side, x=sx * 247.5, y=10, z=130))
    parts.append(s3d.at(s3d.material(
        s3d.box("carcass_back", 470, 12, 445), *OAK), y=214, z=130))
    parts.append(s3d.at(s3d.material(s3d.chamfer(
        s3d.box("lower_shelf", 470, 408, 25), 4), *OAK), y=4, z=130))
    parts.append(s3d.at(s3d.material(
        s3d.box("drawer_divider", 470, 408, 20), *OAK), y=4, z=395))
    parts.append(s3d.at(s3d.material(s3d.chamfer(
        s3d.box("lamp_top", 520, 420, 25), 5), *OAK), y=10, z=575))

    drawer = _drawer()
    s3d.joint("drawer_top", drawer, on=s3d.bbox(parts[4], "-Y-Z"),
              kind="prismatic", axis="-Y", range=(0, 290))
    parts.append(drawer)
    return s3d.assembly("nightstand_1drawer_shelf_oak", *parts)
