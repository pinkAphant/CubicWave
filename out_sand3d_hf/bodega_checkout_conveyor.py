"""bodega_checkout_conveyor — 2400x1100x920 mm supermarket checkout conveyor lane."""
import sand3d as s3d

SLATE = ("painted_metal", "#36404A")
RUBBER = ("rubber", "#1C1E21")
BELT = ("rubber", "#202225")
STEEL = ("brushed_steel", "#B8C0C8")
GLASS = ("glass", "#C8E4EC")


def build():
    parts = []
    # carcass with recessed toe kick + clerk-side access cavity
    cab = s3d.at(s3d.box("checkout_carcass", 2400, 1100, 840), z=0)
    toe_notch = s3d.at(s3d.box("toe_notch_cut", 2200, 30, 100), y=-545, z=0)
    door_cav = s3d.at(s3d.box("clerk_door_cavity_cut", 500, 40, 500), x=-700, y=530, z=180)
    inner_void = s3d.at(s3d.box("carcass_inner_void_cut", 2200, 900, 500), z=140)
    scanner_recess = s3d.at(s3d.box("scanner_recess_cut", 360, 320, 18), x=300, y=-200, z=896)
    cab = s3d.cut(cab, toe_notch, door_cav, inner_void)
    parts.append(s3d.material(cab, *SLATE))

    # top counter surround flush on the carcass, with scanner recess
    counter = s3d.at(s3d.box("counter_top", 2400, 1100, 60), z=840)
    counter = s3d.cut(counter, scanner_recess)
    parts.append(s3d.material(counter, *STEEL))

    # conveyor belt channel + raised guide rails
    parts.append(s3d.material(
        s3d.at(s3d.box("belt_channel", 1300, 480, 20), x=-400, y=80, z=900), *BELT))
    for sy, tag in ((-1, "n"), (1, "s")):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"guide_rail_{tag}", 1300, 40, 60), x=-400, y=80 + sy * 260, z=860), *STEEL))

    # recessed scanner glass pane seated in a counter recess
    parts.append(s3d.material(
        s3d.at(s3d.box("scanner_glass_pane", 340, 300, 18), x=300, y=-200, z=896), *GLASS, opacity=0.5))

    # sloped bagging chute + divider fin at the exit end
    chute = s3d.at(s3d.box("bagging_chute", 300, 560, 14), x=1000, y=100, z=872, ry=-12)
    parts.append(s3d.material(chute, *STEEL))
    fin = s3d.at(s3d.box("chute_divider", 10, 560, 76), x=1000, y=100, z=844)
    parts.append(s3d.material(fin, *STEEL))

    # hinged clerk access door + static hinge bar
    door = s3d.at(s3d.box("clerk_access_door", 500, 24, 500), x=-700, y=526, z=180)
    door = s3d.material(door, *SLATE)
    hinge = s3d.at(s3d.box("door_hinge_bar", 24, 40, 492), x=-940, y=530, z=184)
    hinge = s3d.material(hinge, *STEEL)
    leaf = s3d.group("clerk_door_leaf", door)
    s3d.joint("clerk_cabinet_door", leaf, on=s3d.bbox(cab, "-X+Y-Z"),
              kind="revolute", axis="Z", range=(0, 100))
    parts.append(hinge)
    parts.append(leaf)

    return s3d.assembly("bodega_checkout_conveyor", *parts)
