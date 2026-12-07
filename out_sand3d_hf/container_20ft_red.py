"""Crimson 20ft ISO container with a hollow cargo bay and articulated twin doors."""
import sand3d as s3d

L, W, H = 6058, 2438, 2591
RED = ("painted_metal", "#a72c32")
STEEL = ("steel", "#555c63")
BRUSHED = ("brushed_steel", "#b8bec4")
OAK = ("oak", "#9a7145")
RUBBER = ("rubber", "#242527")


def box(name, w, d, h, x=0, y=0, z=0, mat=RED):
    return s3d.material(s3d.at(s3d.box(name, w, d, h), x=x, y=y, z=z), *mat)


def build():
    parts = [box("steel_chassis", 5702, 2260, 110, z=0, mat=STEEL)]
    for k in range(10):
        parts.append(box(f"oak_cargo_plank_{k}", 5702, 216, 60, y=-1026 + k * 228, z=110, mat=OAK))
    corners = {}
    for xtag, x in (("front", -2940), ("rear", 2940)):
        for ytag, y in (("left", -1130), ("right", 1130)):
            for ztag, z in (("bottom", 0), ("top", 2413)):
                key = (xtag, ytag, ztag)
                corners[key] = box(f"iso_casting_{xtag}_{ytag}_{ztag}", 178, 178, 178, x, y, z, STEEL)
    parts.extend(corners.values())
    for tag, sy in (("left", -1), ("right", 1)):
        parts.append(box(f"bottom_side_rail_{tag}", 5702, 50, 70, y=sy * 1184, z=110))
        parts.append(box(f"top_side_rail_{tag}", 5702, 50, 70, y=sy * 1184, z=2481))
        parts.append(box(f"corrugated_side_skin_{tag}", 5702, 30, 2301, y=sy * 1174, z=180))
        for k in range(18):
            parts.append(box(f"side_corrugation_{tag}_{k}", 55, 35, 2240, x=-2650 + k * 312, y=sy * 1201, z=210))
    parts.append(box("front_end_skin", 30, 2260, 2301, x=-2974, z=180))
    for k in range(7):
        parts.append(box(f"front_end_rib_{k}", 35, 55, 2240, x=-3006, y=-900 + k * 300, z=210))
    parts.append(box("roof_skin", 5702, 2260, 30, z=2521))
    for k in range(18):
        parts.append(box(f"roof_corrugation_{k}", 55, 2260, 40, x=-2650 + k * 312, z=2551))
    parts.append(box("rear_door_header", 118, 2082, 71, x=2910, z=2481))
    parts.append(box("rear_door_sill", 118, 2082, 70, x=2910, z=110))
    doors = {}
    for tag, sy in (("left", -1), ("right", 1)):
        leaf = [box(f"door_{tag}_panel", 70, 1140, 2320, x=2974, y=sy * 575, z=180)]
        for k in range(4):
            leaf.append(box(f"door_{tag}_swage_{k}", 20, 55, 2180, x=3014, y=sy * (150 + k * 270), z=250))
        for k, y in enumerate((sy * 180, sy * 970)):
            with s3d.facets(8):
                rod = s3d.material(s3d.at(s3d.cylinder(f"door_{tag}_cam_rod_{k}", 34, 2200), x=3000, y=y, z=240), *BRUSHED)
            leaf.append(rod)
        leaf.append(box(f"door_{tag}_gasket_edge", 16, 24, 2300, x=3014, y=sy * 1130, z=190, mat=RUBBER))
        doors[tag] = s3d.group(f"door_{tag}_leaf", *leaf)
    s3d.joint("door_left_hinge", doors["left"], on=s3d.bbox(corners[("rear", "left", "bottom")], "+X+Y-Z"), kind="revolute", axis="Z", range=(0, 250))
    s3d.joint("door_right_hinge", doors["right"], on=s3d.bbox(corners[("rear", "right", "bottom")], "+X-Y-Z"), kind="revolute", axis="Z", range=(-250, 0))
    return s3d.assembly("container_20ft_red", *parts, doors["left"], doors["right"])
