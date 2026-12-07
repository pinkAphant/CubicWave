"""kit_coffee_maker_drip — 12-cup countertop drip coffee maker with hinged reservoir lid."""
import sand3d as s3d

BLACK = ("plastic", "#23262A")
STEEL = ("brushed_steel", "#C4C9CF")
GLASS = ("glass", "#D2E7EC")
COFFEE = ("water", "#3A2214")
GREEN = ("light", "#35E06B")


def build():
    parts = []
    # base plinth anchors the whole unit (220 x 270 footprint)
    plinth = s3d.at(s3d.box("base_plinth", 220, 270, 36), z=0)
    parts.append(s3d.material(plinth, *BLACK))
    # rear water tower
    tower = s3d.at(s3d.box("rear_water_tower", 210, 80, 336), y=90, z=4)
    parts.append(s3d.material(tower, *BLACK))
    # top arm reaching forward over the carafe bay
    arm = s3d.at(s3d.box("top_brew_arm", 220, 190, 66), y=0, z=264)
    parts.append(s3d.material(arm, *BLACK))
    # brushed steel front accent face seated on the plinth
    face = s3d.at(s3d.box("steel_front_face", 210, 10, 210), y=-92, z=36)
    parts.append(s3d.material(face, *STEEL))
    with s3d.facets(16):
        # circular hotplate deck at z=36
        hotplate = s3d.at(s3d.cylinder("hotplate_deck", 170, 12), z=36)
        parts.append(s3d.material(hotplate, *BLACK))
        # glowing green brew switch on the face plate
        switch = s3d.at(s3d.cylinder("green_brew_switch", 18, 10),
                        y=-93, z=130)
        switch = s3d.at(switch, rx=90)
        parts.append(s3d.material(switch, *GREEN))
        # faceted glass carafe half-filled with dark coffee
        carafe = s3d.at(s3d.cone("glass_carafe", 150, 130, d2=110), z=48)
        parts.append(s3d.material(carafe, *GLASS))
        brew = s3d.at(s3d.cone("dark_coffee_fill", 132, 62, d2=98), z=50)
        parts.append(s3d.material(brew, *COFFEE))
        carafe_lid = s3d.at(s3d.cone("carafe_black_lid", 108, 14, d2=64),
                            z=178)
        parts.append(s3d.material(carafe_lid, *BLACK))
        handle = s3d.at(s3d.box("carafe_handle", 16, 26, 84), x=62, z=96)
        parts.append(s3d.material(handle, *BLACK))
    # hinged top reservoir lid
    res_lid = s3d.at(s3d.box("reservoir_lid", 210, 74, 10), y=95, z=332)
    res_lid = s3d.material(res_lid, *BLACK)
    lid_grp = s3d.group("brew_lid_leaf", res_lid)
    s3d.joint("brew_lid_hinge", lid_grp, on=s3d.bbox(arm, "+Y+Z"),
              kind="revolute", axis="X", range=(0, 95))
    parts.append(lid_grp)
    return s3d.assembly("kit_coffee_maker_drip", *parts)
