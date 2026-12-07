"""Enterable 3 x 3 m toll booth with a real hinged door and sliding service window."""
import sand3d as s3d

WALL = ("painted_metal", "#d4d0bd")
TRIM = ("painted_metal", "#31515b")
GLASS = ("glass", "#a9d4dc")
WOOD = ("walnut", "#6d4b32")

PIECE_META = {
    "colliderMode": "trimesh",
    "mass_kg": {"toll_door_hinge": 32.0, "toll_window_slide": 18.0},
    "roles": {"toll_door_hinge": "toll_door", "toll_window_slide": "toll_service_window"},
    "scene_extras": {"interiorClearWidthMm": 2600, "doorApertureMm": [900, 2100], "serviceApertureMm": [1400, 900]},
}


def build():
    parts = [s3d.material(s3d.box("booth_floor", 3000, 3000, 200), *WALL)]
    parts.append(s3d.material(s3d.at(s3d.box("booth_roof", 3000, 3000, 200), z=2800), *TRIM))
    parts.append(s3d.material(s3d.at(s3d.box("wall_north", 3000, 200, 2600), y=1400, z=200), *WALL))
    parts.append(s3d.material(s3d.at(s3d.box("wall_east", 200, 2600, 2600), x=1400, z=200), *WALL))

    # South personnel aperture: X -450..450, Z 200..2300, no hidden wall slab.
    parts.append(s3d.material(s3d.at(s3d.box("door_panel_left", 1050, 200, 2600), x=-975, y=-1400, z=200), *WALL))
    parts.append(s3d.material(s3d.at(s3d.box("door_panel_right", 1050, 200, 2600), x=975, y=-1400, z=200), *WALL))
    parts.append(s3d.material(s3d.at(s3d.box("door_lintel", 900, 200, 500), y=-1400, z=2300), *WALL))
    door = s3d.material(s3d.at(s3d.box("toll_door_leaf", 860, 60, 2060), y=-1400, z=220), *WOOD)
    handle = s3d.material(s3d.at(s3d.box("toll_door_handle", 50, 100, 80), x=330, y=-1370, z=1050), *TRIM)
    door = s3d.group("toll_door_body", door, handle)
    s3d.joint("toll_door_hinge", door, on=s3d.bbox(parts[4], "+X-Z"), kind="revolute", axis="Z", range=(0, 95))
    parts.append(door)

    # West service aperture: Y -700..700, Z 1100..2000. Four wall members surround it.
    parts.append(s3d.material(s3d.at(s3d.box("service_wall_below", 200, 3000, 900), x=-1400, z=200), *WALL))
    parts.append(s3d.material(s3d.at(s3d.box("service_wall_above", 200, 3000, 800), x=-1400, z=2000), *WALL))
    parts.append(s3d.material(s3d.at(s3d.box("service_wall_south", 200, 800, 900), x=-1400, y=-1100, z=1100), *WALL))
    parts.append(s3d.material(s3d.at(s3d.box("service_wall_north", 200, 800, 900), x=-1400, y=1100, z=1100), *WALL))
    pane = s3d.material(s3d.at(s3d.box("service_window_pane", 24, 1360, 860), x=-1400, z=1120), *GLASS, opacity=0.35)
    s3d.joint("toll_window_slide", pane, on=s3d.bbox(parts[-1], "+Y"), kind="prismatic", axis="Y", range=(0, 700))
    parts.append(pane)
    parts.append(s3d.material(s3d.at(s3d.box("service_counter", 600, 1800, 200), x=-1050, z=900), *WOOD))
    return s3d.assembly("c12_toll_booth_3x3", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_toll_booth_3x3.glb")
