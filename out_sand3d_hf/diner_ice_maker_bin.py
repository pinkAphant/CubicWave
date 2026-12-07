"""Commercial under-counter stainless cube ice maker with hinged ice_bin_door."""
import sand3d as s3d

STEEL = ("brushed_steel", "#C2C8CE")
BLACK_PLASTIC = ("plastic", "#24282E")
ICE_SNOW = ("snow", "#EAF6FA")


def build():
    parts = []
    # 4 black plastic legs at z=0..140
    with s3d.facets(8):
        for sx in (-330, 330):
            for sy in (-320, 320):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"leg_{sx}_{sy}", 48, 140), *BLACK_PLASTIC), x=sx, y=sy, z=0))

    # Lower cabinet (760 x 720 x 340 at y=10, z=140..480) + intake grille slats proud on front
    parts.append(s3d.at(s3d.material(s3d.box("lower_cabinet", 760, 720, 340), *STEEL), y=10, z=140))
    for i, gz in enumerate((200, 260, 320), 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"grille_slat_{i}", 640, 24, 20), *BLACK_PLASTIC), y=-356, z=gz))

    # Hollowed top insulated ice-storage well (z=480..980)
    parts.append(s3d.at(s3d.material(s3d.box("well_left", 40, 740, 500), *STEEL), x=-360, z=480))
    parts.append(s3d.at(s3d.material(s3d.box("well_right", 40, 740, 500), *STEEL), x=360, z=480))
    parts.append(s3d.at(s3d.material(s3d.box("well_rear", 680, 40, 500), *STEEL), y=350, z=480))
    parts.append(s3d.at(s3d.material(s3d.box("well_apron", 680, 40, 160), *STEEL), y=-350, z=480))
    top_hood = s3d.at(s3d.material(s3d.box("top_hood", 680, 260, 100), *STEEL), y=200, z=880)
    parts.append(top_hood)

    # Faceted translucent snow ice mound inside well
    with s3d.facets(6):
        ice = s3d.material(s3d.dome("ice_mound", 520, 160), *ICE_SNOW)
        parts.append(s3d.at(ice, y=-20, z=480))

    # Black plastic lift-up bin door with horizontal handle via `ice_bin_door`
    door_panel = s3d.at(s3d.material(s3d.box("bin_door_panel", 676, 36, 260), *BLACK_PLASTIC), y=-260, z=636)
    door_handle = s3d.at(s3d.material(s3d.box("bin_door_handle", 520, 26, 26), *STEEL), y=-280, z=660)
    door_group = s3d.group("ice_bin_door_group", door_panel, door_handle)
    parts.append(s3d.joint("ice_bin_door", door_group, on=s3d.bbox(top_hood, "-Y"), kind="revolute", axis="X", range=(0, 85)))

    return s3d.assembly("diner_ice_maker_bin", *parts)
