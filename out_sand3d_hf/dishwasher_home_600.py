"""dishwasher_home_600: 600x600x860 under-counter residential dishwasher.

Brushed_steel tub chassis (#B2BAC0) with 100mm black toe kick, real hollowed
stainless wash interior (520x540x640) with bottom spray arm and upper rack
rails. Sliding slatted lower dish rack pulls forward via
s3d.joint('rack_lower', rack, kind='prismatic', axis='-Y', range=(0, 420)).
Full front stainless door with recessed top handle pocket and cycle indicator
LEDs drops flat via s3d.joint('dishwasher_door', door, kind='revolute',
axis='-X', range=(0, 90)).
"""
import sand3d as s3d

W, D, H = 600, 600, 860
STEEL = ("brushed_steel", "#B2BAC0")
STAINLESS = ("brushed_steel", "#C9CFD4")
BLACK = ("plastic", "#1E2124")
RACK = ("plastic", "#DCE0E3")
CHROME = ("chrome", "#D9DEE2")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "washer_body",
    "mass_kg": {"washer_body": 32.0, "dishwasher_door": 9.0, "rack_lower": 4.0},
    "root_extras": {"propRole": "dishwasher", "socketType": "prop", "contactDots": []},
    "no_collider": [],
}


def build():
    # chassis with true hollowed wash cavity
    chassis = s3d.at(s3d.box("washer_body", 600, 600, 860), z=0)
    cavity = s3d.at(s3d.box("wash_cavity_cut", 520, 540, 640), y=0, z=110)
    toe_slot = s3d.at(s3d.box("toe_slot_cut", 560, 56, 96), y=-268, z=4)
    chassis = s3d.cut(chassis, cavity, toe_slot)
    chassis = s3d.material(chassis, *STEEL)

    # 100mm black toe kick seated in the slot at the front base
    toe = s3d.material(
        s3d.at(s3d.box("toe_kick", 556, 52, 92), y=-268, z=2), *BLACK)

    # stainless wash-tub liner (open top)
    liner = s3d.at(s3d.box("wash_tub", 512, 532, 636), y=0, z=112)
    liner = s3d.shell(liner, 8, open="+Z")
    liner = s3d.material(liner, *STAINLESS)

    # bottom spray arm + spinner
    with s3d.facets(10):
        spray_hub = s3d.material(
            s3d.at(s3d.cylinder("spray_hub", 70, 44), y=0, z=120), *STAINLESS)
    spray_arm = s3d.material(
        s3d.at(s3d.box("spray_arm", 400, 34, 16), y=0, z=160), *STAINLESS)

    # upper rack rails fixed to tub side walls
    rail_l = s3d.material(
        s3d.at(s3d.box("upper_rail_l", 12, 460, 18), x=-246, y=0, z=560), *CHROME)
    rail_r = s3d.material(
        s3d.at(s3d.box("upper_rail_r", 12, 460, 18), x=246, y=0, z=560), *CHROME)

    # sliding slatted lower dish rack tray 500x460x140
    rack_base = s3d.material(
        s3d.at(s3d.box("rack_lower", 480, 440, 24), y=10, z=130), *RACK)
    for i in range(4):
        rack_base = s3d.join(rack_base, s3d.material(
            s3d.at(s3d.box(f"rack_slat_{i+1}", 460, 22, 110), y=-135 + i * 90,
                   z=154), *RACK))
    for i in range(3):
        rack_base = s3d.join(rack_base, s3d.material(
            s3d.at(s3d.box(f"rack_tine_{i+1}", 14, 420, 50), x=-120 + i * 120,
                   z=154), *RACK))
    rack = rack_base
    s3d.joint("rack_lower", rack, on=s3d.bbox(chassis, "-Y-Z"), kind="prismatic",
              axis="-Y", range=(0, 420))

    # full front stainless door with recessed top handle pocket + LEDs
    door_panel = s3d.at(s3d.box("dishwasher_door", 584, 60, 560), z=0)
    # recessed top handle pocket
    pocket = s3d.at(s3d.box("handle_pocket_cut", 320, 30, 46), y=-34, z=500)
    door_panel = s3d.cut(door_panel, pocket)
    door_panel = s3d.material(door_panel, *STAINLESS)
    handle_grip = s3d.material(
        s3d.at(s3d.box("handle_grip", 300, 11, 20), y=-24, z=505), *CHROME)
    leds = []
    for i, col in enumerate(["#4DE88C", "#E8C84D", "#4DA8E8"]):
        with s3d.facets(8):
            door_panel = s3d.cut(door_panel, s3d.at(
                s3d.cylinder(f"led_recess_{i+1}", 16, 8), x=-40 + i * 40, y=-26,
                z=430, rx=90))
            leds.append(s3d.material(
                s3d.at(s3d.cylinder(f"led_button_{i+1}", 12, 8), x=-40 + i * 40,
                       y=-21.5, z=430, rx=90), "light", col))
    door = s3d.group("door_leaf", door_panel, handle_grip, *leds)
    door = s3d.at(door, y=-268, z=120)

    s3d.joint("dishwasher_door", door, on=s3d.bbox(chassis, "-Y-Z"),
              kind="revolute", axis="-X", range=(0, 90))

    return s3d.assembly("dishwasher_home_600", chassis, toe, liner, spray_hub,
                        spray_arm, rail_l, rail_r, rack, door)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/dishwasher_home_600.glb")
