"""bakers_rack_narrow_pine_utility: 620x400x1620 narrow 4-tier pine baker's rack.

Matte painted_metal frame (#3A4048, 24x24mm square uprights + ties) supporting
four solid pine shelves (#C59B65): bottom z=140, mid-lower z=480, work deck
z=850, upper z=1300. Doorless open rack, open front at -Y, floor z=0.
"""
import sand3d as s3d

W, D, H = 620, 400, 1620
PINE = ("pine", "#C59B65")
METAL = ("painted_metal", "#3A4048")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "bakers_rack_frame",
    "mass_kg": {"bakers_rack_frame": 22.0},
    "root_extras": {"propRole": "bakers_rack", "socketType": "prop", "contactDots": []},
    "no_collider": [],
}


def build():
    # four solid pine shelves (separate solids to keep per-part islands valid)
    shelf_bottom = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("shelf_bottom", 572, 352, 24), z=140), 4, "top"),
        *PINE)
    shelf_mid = s3d.material(
        s3d.at(s3d.box("shelf_mid_lower", 572, 352, 24), z=480), *PINE)
    shelf_deck = s3d.material(
        s3d.chamfer(s3d.at(s3d.box("shelf_work_deck", 572, 352, 30), z=850), 4, "top"),
        *PINE)
    shelf_upper = s3d.material(
        s3d.at(s3d.box("shelf_upper", 572, 352, 24), z=1300), *PINE)

    # matte painted_metal frame: 24x24mm uprights + horizontal ties
    upright_fl = s3d.material(
        s3d.at(s3d.box("upright_fl", 24, 24, 1620), x=-298, y=-188), *METAL)
    upright_fr = s3d.material(
        s3d.at(s3d.box("upright_fr", 24, 24, 1620), x=298, y=-188), *METAL)
    upright_bl = s3d.material(
        s3d.at(s3d.box("upright_bl", 24, 24, 1620), x=-298, y=188), *METAL)
    upright_br = s3d.material(
        s3d.at(s3d.box("upright_br", 24, 24, 1620), x=298, y=188), *METAL)
    tie_f1 = s3d.material(
        s3d.at(s3d.box("tie_front_bottom", 572, 24, 24), y=-188, z=140), *METAL)
    tie_b1 = s3d.material(
        s3d.at(s3d.box("tie_back_bottom", 572, 24, 24), y=188, z=140), *METAL)
    tie_f2 = s3d.material(
        s3d.at(s3d.box("tie_front_deck", 572, 24, 24), y=-188, z=850), *METAL)
    tie_b2 = s3d.material(
        s3d.at(s3d.box("tie_back_deck", 572, 24, 24), y=188, z=850), *METAL)
    tie_f3 = s3d.material(
        s3d.at(s3d.box("tie_front_upper", 572, 24, 24), y=-188, z=1300), *METAL)
    tie_b3 = s3d.material(
        s3d.at(s3d.box("tie_back_upper", 572, 24, 24), y=188, z=1300), *METAL)
    guard = s3d.material(
        s3d.at(s3d.box("work_deck_back_guard", 572, 12, 60), y=170, z=880), *METAL)
    frame = s3d.group("bakers_rack_frame", upright_fl, upright_fr, upright_bl,
                      upright_br, tie_f1, tie_b1, tie_f2, tie_b2, tie_f3, tie_b3,
                      guard)

    return s3d.assembly("bakers_rack_narrow_pine_utility", shelf_bottom,
                        shelf_mid, shelf_deck, shelf_upper, frame)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/bakers_rack_narrow_pine_utility.glb")
