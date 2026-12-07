"""dishwasher_home_450_slim: 450x600x860 slimline apartment under-counter dishwasher.

White painted_metal casing (#EFF1F2) with hollowed stainless wash interior
(380x540x640) containing dish-tine baskets and a spray spinner. Front drop-down
door with integrated chrome handle and wash-cycle dial swings via
s3d.joint('dishwasher_door', door, kind='revolute', axis='-X', range=(0, 90)).
"""
import sand3d as s3d

W, D, H = 450, 600, 860
WHITE = ("painted_metal", "#EFF1F2")
STAINLESS = ("brushed_steel", "#C7CDD1")
CHROME = ("chrome", "#D9DEE2")
DARK = ("plastic", "#3A3F44")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "washer_body",
    "mass_kg": {"washer_body": 26.0, "dishwasher_door": 7.0},
    "root_extras": {"propRole": "dishwasher", "socketType": "prop", "contactDots": []},
    "no_collider": [],
}


def build():
    # outer white casing with true hollowed wash cavity
    casing = s3d.at(s3d.box("washer_body", 450, 600, 860), z=0)
    cavity = s3d.at(s3d.box("wash_cavity_cut", 380, 540, 640), y=10, z=110)
    casing = s3d.cut(casing, cavity)
    casing = s3d.material(casing, *WHITE)

    # stainless wash-tub liner inside the hollow (open top)
    liner = s3d.at(s3d.box("wash_tub", 372, 532, 632), y=10, z=110)
    liner = s3d.shell(liner, 8, open="+Z")
    liner = s3d.material(liner, *STAINLESS)

    # fixed dish-tine basket: dark rack base + chrome tines (grouped, materials kept)
    rack_base = s3d.material(
        s3d.at(s3d.box("dish_basket", 340, 440, 140), y=0, z=112), *DARK)
    tines = []
    for i in range(5):
        tines.append(s3d.material(
            s3d.at(s3d.box(f"tine_{i+1}", 340, 10, 60), y=-160 + i * 80, z=248),
            *CHROME))
    basket = s3d.group("dish_basket_group", rack_base, *tines)

    # spray spinner on a feed column rising from the basket tines
    spray_pipe = s3d.material(
        s3d.at(s3d.cylinder("spray_column", 16, 102), y=0, z=250), *STAINLESS)
    with s3d.facets(10):
        spinner_hub = s3d.material(
            s3d.at(s3d.cylinder("spray_hub", 60, 40), y=0, z=310), *STAINLESS)
    spinner_arm = s3d.material(
        s3d.at(s3d.box("spray_arm", 300, 30, 14), y=0, z=346), *STAINLESS)

    # front drop-down door with integrated chrome handle and cycle dial
    door_panel = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("dishwasher_door", 434, 40, 500), z=0), 6, "all"),
        *WHITE)
    door_face = s3d.material(
        s3d.at(s3d.box("door_steel_face", 400, 8, 460), y=-17, z=20), *STAINLESS)
    handle = s3d.material(
        s3d.at(s3d.box("door_handle", 260, 22, 26), y=-10.5, z=420), *CHROME)
    dial = s3d.material(
        s3d.at(s3d.cylinder("cycle_dial", 46, 12), y=-9.5, z=90, rx=90), *CHROME)
    door = s3d.group("door_leaf", door_panel, door_face, handle, dial)
    # seat the closed door flush with the casing front, over the cavity mouth
    door = s3d.at(door, y=-276, z=120)

    s3d.joint("dishwasher_door", door, on=s3d.bbox(casing, "-Y-Z"),
              kind="revolute", axis="-X", range=(0, 90))

    return s3d.assembly("dishwasher_home_450_slim", casing, liner, basket,
                        spray_pipe, spinner_hub, spinner_arm, door)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/dishwasher_home_450_slim.glb")
