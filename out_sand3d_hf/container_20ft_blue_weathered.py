"""Weathered navy ISO container with real forklift apertures and cargo doors."""
import sand3d as s3d

L, W, H = 6058, 2438, 2591
BLUE = ("painted_metal", "#254d68")
FADED = ("painted_metal", "#3d6579")
RUST = ("steel", "#82452c")
STEEL = ("steel", "#535b61")
BRUSHED = ("brushed_steel", "#aeb9bf")
PINE = ("pine", "#b18a57")
RUBBER = ("rubber", "#25282a")


def box(name, w, d, h, x=0, y=0, z=0, mat=BLUE):
    return s3d.material(s3d.at(s3d.box(name, w, d, h), x=x, y=y, z=z), *mat)


def build():
    parts = [box("underfloor_crossmember_pan", 5702, 2260, 90, z=20, mat=STEEL)]
    for k in range(10):
        parts.append(box(f"pine_deck_plank_{k}", 5702, 216, 60, y=-1026 + k * 228, z=110, mat=PINE))
    corners = {}
    for xtag, x in (("front", -2940), ("rear", 2940)):
        for ytag, y in (("left", -1130), ("right", 1130)):
            for ztag, z in (("bottom", 0), ("top", 2413)):
                key = (xtag, ytag, ztag)
                corners[key] = box(f"corner_casting_{xtag}_{ytag}_{ztag}", 178, 178, 178, x, y, z, RUST)
    parts.extend(corners.values())
    for tag, sy in (("left", -1), ("right", 1)):
        rail = s3d.at(s3d.box(f"forklift_sill_{tag}", 5702, 50, 110), y=sy * 1184, z=0)
        for k, x in enumerate((-1450, 1450)):
            cutter = s3d.at(s3d.box(f"forklift_cutter_{tag}_{k}", 360, 120, 70), x=x, y=sy * 1184, z=20)
            rail = s3d.cut(rail, cutter)
        parts.append(s3d.material(rail, *STEEL))
        parts.append(box(f"top_side_rail_{tag}", 5702, 50, 70, y=sy * 1184, z=2481))
        parts.append(box(f"blue_side_skin_{tag}", 5702, 30, 2301, y=sy * 1174, z=180, mat=FADED))
        for k in range(18):
            parts.append(box(f"blue_side_rib_{tag}_{k}", 55, 35, 2240, x=-2650 + k * 312, y=sy * 1201, z=210))
        for k, x in enumerate((-2760, 2760)):
            parts.append(box(f"rust_corner_patch_{tag}_{k}", 170, 12, 420, x=x, y=sy * 1213, z=1840, mat=RUST))
    parts.append(box("navy_front_end", 30, 2260, 2301, x=-2974, z=180))
    for k in range(7):
        parts.append(box(f"front_end_corrugation_{k}", 35, 55, 2240, x=-3006, y=-900 + k * 300, z=210))
    parts.append(box("weathered_roof_skin", 5702, 2260, 30, z=2521))
    for k in range(18):
        parts.append(box(f"roof_rib_{k}", 55, 2260, 40, x=-2650 + k * 312, z=2551))
    parts.extend([box("cargo_header", 118, 2082, 71, x=2910, z=2481), box("cargo_sill", 118, 2082, 70, x=2910, z=110)])
    doors = {}
    for tag, sy in (("left", -1), ("right", 1)):
        leaf = [box(f"door_{tag}_panel", 70, 1140, 2320, x=2974, y=sy * 575, z=180)]
        for k in range(4):
            leaf.append(box(f"door_{tag}_corrugation_{k}", 20, 55, 2180, x=3014, y=sy * (150 + k * 270), z=250))
        for k, y in enumerate((sy * 180, sy * 970)):
            with s3d.facets(8):
                leaf.append(s3d.material(s3d.at(s3d.cylinder(f"door_{tag}_dual_cam_{k}", 34, 2200), x=3000, y=y, z=240), *BRUSHED))
        leaf.append(box(f"door_{tag}_rubber_seal", 16, 24, 2300, x=3014, y=sy * 1130, z=190, mat=RUBBER))
        doors[tag] = s3d.group(f"door_{tag}_leaf", *leaf)
    s3d.joint("door_left_hinge", doors["left"], on=s3d.bbox(corners[("rear", "left", "bottom")], "+X+Y-Z"), kind="revolute", axis="Z", range=(0, 250))
    s3d.joint("door_right_hinge", doors["right"], on=s3d.bbox(corners[("rear", "right", "bottom")], "+X-Y-Z"), kind="revolute", axis="Z", range=(-250, 0))
    return s3d.assembly("container_20ft_blue_weathered", *parts, doors["left"], doors["right"])
