"""Compact C12-bay 10ft jobsite steel shipping/storage container at z=0 (3000x2438x2591mm) in bright safety yellow painted_metal. Eight ISO corner blocks, hollow walk-in interior with pine plank deck (z=110..170), ribbed corrugated side/back/roof walls, and twin real outward-hinged steel front cargo doors with brushed_steel cam lock bars (joints door_left_hinge, door_right_hinge). Materials: painted_metal, steel, brushed_steel, pine."""
import sand3d as s3d

L, W, H = 3000, 2438, 2591
YELLOW = ("painted_metal", "#e8c21a")
STEEL = ("steel", "#7d8288")
BRUSHED = ("brushed_steel", "#b8bcc2")
PINE = ("pine", "#c88a42")

PIECE_META = {
    "mass_kg": {"chassis_pan": 900.0, "door_left_leaf": 48.0, "door_right_leaf": 48.0},
    "roles": {"door_left_leaf": "cargo_door", "door_right_leaf": "cargo_door"},
    "scene_extras": {"interiorClearWidthMm": 2080, "doorApertureMm": [2072, 2120]},
}


def build():
    # Chassis pan (2mm inset from the corner-block faces) and pine walk-in deck.
    chassis = s3d.material(s3d.at(s3d.box("chassis_pan", 2996, 2434, 110), z=0), *STEEL)
    deck = s3d.material(s3d.at(s3d.box("pine_deck", 2760, 2200, 60), x=60, z=110), *PINE)

    # Eight ISO corner blocks (178 cubes) at the four corners, top and bottom.
    blocks = {}
    for cx, sx in (("f", -1411), ("b", 1411)):
        for cy, sy in (("l", -1130), ("r", 1130)):
            for cz, z0 in (("b", 10), ("t", 2413)):
                blk = s3d.at(s3d.box(f"corner_{cx}{cy}{cz}", 178, 178, 178), x=sx, y=sy, z=z0)
                blocks[(cx, cy, cz)] = s3d.material(blk, *YELLOW)

    # Bottom side rails bridging chassis to walls between the corner blocks.
    rails = [
        s3d.material(s3d.at(s3d.box(f"side_rail_{tag}", 2996, 30, 60), y=sy * 1184, z=110), *YELLOW)
        for tag, sy in (("l", -1), ("r", 1))
    ]

    # Corrugated side walls: inset panels (z=170..2551) with proud vertical ribs.
    walls = []
    for tag, sy in (("l", -1), ("r", 1)):
        panel = s3d.at(s3d.box(f"side_panel_{tag}", 2996, 30, 2381), y=sy * 1184, z=170)
        walls.append(s3d.material(panel, *YELLOW))
        for k in range(7):
            rib = s3d.at(s3d.box(f"side_rib_{tag}_{k}", 60, 20, 2381), x=-1200 + k * 400, y=sy * 1209, z=170)
            walls.append(s3d.material(rib, *YELLOW))

    # Back wall (corrugated end at +X, 2mm inset) with interior swage ribs.
    back = s3d.material(s3d.at(s3d.box("back_panel", 28, 2338, 2441), x=1484, z=110), *YELLOW)
    back_ribs = [
        s3d.material(s3d.at(s3d.box(f"back_rib_{k}", 20, 60, 2301), x=1460, y=-1000 + k * 400, z=180), *YELLOW)
        for k in range(6)
    ]

    # Roof panel with corrugated ribs running across the width.
    roof = s3d.material(s3d.at(s3d.box("roof_panel", 2996, 2338, 30), z=2551), *YELLOW)
    roof_ribs = [
        s3d.material(s3d.at(s3d.box(f"roof_rib_{k}", 60, W, 10), x=-1200 + k * 400, z=2581), *YELLOW)
        for k in range(7)
    ]

    # Front door frame: header and sill between the front corner blocks.
    header = s3d.material(s3d.at(s3d.box("door_header", 172, 2338, 113), x=-1412, z=2300), *YELLOW)
    sill = s3d.material(s3d.at(s3d.box("door_sill", 172, 2338, 60), x=-1412, z=110), *YELLOW)

    # Twin outward-hinged cargo doors with cam lock bars, panel ribs, and hinge barrels.
    doors = {}
    for tag, sy in (("left", -1), ("right", 1)):
        panel = s3d.at(s3d.box(f"door_{tag}_panel", 40, 1030, 2120), x=-1450, y=sy * 521, z=175)
        s3d.material(panel, *YELLOW)
        ribs = []
        for k in range(3):
            rib = s3d.at(s3d.box(f"door_{tag}_rib_{k}", 10, 40, 2020), x=-1475, y=sy * (260 + k * 260), z=225)
            ribs.append(s3d.material(rib, *YELLOW))
        bars = []
        for k, by in enumerate((sy * 900, sy * 200)):
            with s3d.facets(8):
                bar = s3d.at(s3d.cylinder(f"door_{tag}_cam_bar_{k}", 36, 2070), x=-1482, y=by, z=200)
            bars.append(s3d.material(bar, *BRUSHED))
        barrels = []
        for k in range(3):
            with s3d.facets(8):
                hb = s3d.at(s3d.cylinder(f"door_{tag}_hinge_barrel_{k}", 50, 200), x=-1470, y=sy * 1036, z=300 + k * 700)
            barrels.append(s3d.material(hb, *BRUSHED))
        doors[tag] = s3d.group(f"door_{tag}_leaf", panel, *ribs, *bars, *barrels)

    s3d.joint("door_left_hinge", doors["left"],
              on=s3d.bbox(blocks[("f", "l", "b")], "-X+Y-Z"),
              kind="revolute", axis="Z", range=(0, 240))
    s3d.joint("door_right_hinge", doors["right"],
              on=s3d.bbox(blocks[("f", "r", "b")], "-X-Y-Z"),
              kind="revolute", axis="Z", range=(-240, 0))

    return s3d.assembly(
        "container_10ft_mini_storage",
        chassis, deck, *blocks.values(), *rails, *walls, back, *back_ribs,
        roof, *roof_ribs, header, sill, doors["left"], doors["right"],
    )
