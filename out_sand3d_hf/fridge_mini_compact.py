"""fridge_mini_compact: 500x520x840 compact under-counter / dorm mini-fridge.

Matte black painted_metal cabinet (#2A2E33) with hollowed interior (420x400x720,
2 shelves at z=260 and z=490 + top chiller box). Flush chamfered door with top
recessed pocket handle hinges via s3d.joint('fridge_door', door, kind='revolute',
axis='-Z', range=(0, 110)).
"""
import sand3d as s3d

W, D, H = 500, 520, 840
BLACK = ("painted_metal", "#2A2E33")
INNER = ("plastic", "#E8EAEC")
SHELF = ("glass", "#CFE3E8")
CHROME = ("chrome", "#D9DEE2")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "fridge_body",
    "mass_kg": {"fridge_body": 24.0, "fridge_door": 8.0},
    "root_extras": {"propRole": "mini_fridge", "socketType": "prop", "contactDots": []},
    "no_collider": [],
}


def build():
    # matte black cabinet shell with true hollowed interior 420x400x720
    cabinet = s3d.at(s3d.box("fridge_body", 500, 520, 840), z=0)
    cavity = s3d.at(s3d.box("interior_cavity_cut", 420, 400, 720), y=-40, z=60)
    cabinet = s3d.cut(cabinet, cavity)
    cabinet = s3d.material(cabinet, *BLACK)

    # light interior liner (open front at -Y)
    liner = s3d.at(s3d.box("interior_liner", 412, 392, 712), y=-36, z=64)
    liner = s3d.shell(liner, 8, open="-Y")
    liner = s3d.material(liner, *INNER)

    # two glass shelves at z=260 and z=490
    shelf_1 = s3d.material(
        s3d.at(s3d.box("shelf_lower", 404, 380, 10), y=-36, z=260), *SHELF)
    shelf_2 = s3d.material(
        s3d.at(s3d.box("shelf_upper", 404, 380, 10), y=-36, z=490), *SHELF)

    # top chiller box across the interior top
    chiller = s3d.material(
        s3d.at(s3d.box("chiller_box", 404, 380, 88), y=-36, z=682), *INNER)

    # flush chamfered door with top recessed pocket handle (local coords)
    door_panel = s3d.at(s3d.box("fridge_door", 484, 60, 800), z=0)
    pocket = s3d.at(s3d.box("pocket_handle_cut", 260, 30, 46), y=-34, z=707)
    door_panel = s3d.cut(door_panel, pocket)
    door_panel = s3d.chamfer(door_panel, 10, "all")
    door_panel = s3d.material(door_panel, *BLACK)
    grip = s3d.material(
        s3d.at(s3d.box("pocket_handle_grip", 240, 12, 16), y=-24.5, z=720), *CHROME)
    door = s3d.group("door_leaf", door_panel, grip)
    # closed door sits over the cavity mouth, slightly proud of the cabinet face
    door = s3d.at(door, y=-228, z=20)

    # hinges about the right-hand front stile (axis -Z), opening 110 degrees
    s3d.joint("fridge_door", door, on=s3d.bbox(cabinet, "+X-Y-Z"),
              kind="revolute", axis="-Z", range=(0, 110))

    return s3d.assembly("fridge_mini_compact", cabinet, liner, shelf_1, shelf_2,
                        chiller, door)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/fridge_mini_compact.glb")
