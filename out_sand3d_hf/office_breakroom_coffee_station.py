"""Office breakroom coffee and refreshment counter station seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#C49862")
KICK = ("rubber", "#24262A")
MARBLE = ("marble", "#32363C")
STEEL = ("brushed_steel", "#C4C9CF")
GLASS = ("glass", "#D8E8EE")
COFFEE = ("water", "#3B2214")
CERAMIC = ("ceramic", "#F4F1E8")
BLACK = ("plastic", "#23262A")


def build():
    # Dark rubber kick strip at z=0
    kick = s3d.at(
        s3d.material(s3d.box("kick_strip", 1440, 580, 80), *KICK),
        y=20,
        z=0,
    )

    # Hollowed light oak base cabinet (z=80..860)
    cab_outer = s3d.at(
        s3d.material(s3d.box("base_cabinet", 1480, 620, 780), *OAK),
        y=20,
        z=80,
    )
    cab_cavity = s3d.at(
        s3d.box("cab_cavity", 1380, 540, 680),
        y=-30,
        z=130,
    )
    cabinet = s3d.cut(cab_outer, cab_cavity)

    # Twin hinged oak doors with brushed steel handles
    door_l_panel = s3d.at(
        s3d.material(s3d.box("door_l_panel", 720, 20, 740), *OAK),
        x=-365,
        y=-300,
        z=100,
    )
    door_l_pull = s3d.at(
        s3d.material(s3d.box("door_l_pull", 16, 20, 140), *STEEL),
        x=-45,
        y=-318,
        z=620,
    )
    door_l_grp = s3d.group("break_door_l_group", door_l_panel, door_l_pull)
    hinge_l = s3d.joint(
        "break_door_l",
        door_l_grp,
        on=s3d.bbox(cabinet, "-X-Y-Z"),
        kind="revolute",
        axis="-Z",
        range=(0, 105),
    )

    door_r_panel = s3d.at(
        s3d.material(s3d.box("door_r_panel", 720, 20, 740), *OAK),
        x=365,
        y=-300,
        z=100,
    )
    door_r_pull = s3d.at(
        s3d.material(s3d.box("door_r_pull", 16, 20, 140), *STEEL),
        x=45,
        y=-318,
        z=620,
    )
    door_r_grp = s3d.group("break_door_r_group", door_r_panel, door_r_pull)
    hinge_r = s3d.joint(
        "break_door_r",
        door_r_grp,
        on=s3d.bbox(cabinet, "+X-Y-Z"),
        kind="revolute",
        axis="Z",
        range=(0, 105),
    )

    # Dark marble countertop (1500 x 660 x 40 at z=860..900)
    counter = s3d.at(
        s3d.material(s3d.box("marble_countertop", 1500, 660, 40), *MARBLE),
        z=860,
    )

    # Twin-burner commercial brushed_steel coffee brewer (z=900..1420)
    brewer_base = s3d.at(
        s3d.material(s3d.box("brewer_base", 500, 340, 40), *STEEL),
        x=-340,
        y=80,
        z=900,
    )
    brewer_tower = s3d.at(
        s3d.material(s3d.box("brewer_tower", 480, 160, 440), *STEEL),
        x=-340,
        y=166,
        z=940,
    )
    brewer_head = s3d.at(
        s3d.material(s3d.box("brewer_head", 500, 340, 80), *STEEL),
        x=-340,
        y=80,
        z=1340,
    )

    # Two glass carafes filled with dark coffee
    carafes = []
    with s3d.facets(8):
        for cx in (-450, -230):
            carafe = s3d.at(
                s3d.material(s3d.cylinder(f"carafe_glass_{cx}", 150, 170), *GLASS),
                x=cx,
                y=10,
                z=940,
            )
            liq = s3d.at(
                s3d.material(s3d.cylinder(f"carafe_coffee_{cx}", 134, 110), *COFFEE),
                x=cx,
                y=10,
                z=938,
            )
            carafes.extend([carafe, liq])

    # Stacked white ceramic mug pyramid
    mugs = []
    with s3d.facets(6):
        for i, mx in enumerate((120, 215, 310)):
            mugs.append(s3d.at(s3d.material(s3d.cylinder(f"mug_bot_{i}", 84, 92), *CERAMIC), x=mx, y=60, z=900))
        for i, mx in enumerate((168, 262)):
            mugs.append(s3d.at(s3d.material(s3d.cylinder(f"mug_mid_{i}", 84, 92), *CERAMIC), x=mx, y=60, z=992))
        mugs.append(s3d.at(s3d.material(s3d.cylinder("mug_top", 84, 92), *CERAMIC), x=215, y=60, z=1084))

    # Black plastic cup/stirrer caddy
    caddy = s3d.at(
        s3d.material(s3d.box("cup_stirrer_caddy", 220, 220, 180), *BLACK),
        x=540,
        y=60,
        z=900,
    )

    return s3d.assembly(
        "office_breakroom_coffee_station",
        kick,
        cabinet,
        hinge_l,
        hinge_r,
        counter,
        brewer_base,
        brewer_tower,
        brewer_head,
        *carafes,
        *mugs,
        caddy,
    )
