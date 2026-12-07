"""Open-roof oxidized salvage container with three removable cross-bows."""
import sand3d as s3d

L, W, H = 6058, 2438, 2591
RUST = ("painted_metal", "#93451f")
DARK_RUST = ("painted_metal", "#663923")
STEEL = ("steel", "#665c52")
OAK = ("oak", "#756044")


def box(name, w, d, h, x=0, y=0, z=0, mat=RUST):
    return s3d.material(s3d.at(s3d.box(name, w, d, h), x=x, y=y, z=z), *mat)


def build():
    parts = [box("salvage_chassis", 5702, 2260, 110, mat=STEEL)]
    for k in range(10):
        parts.append(box(f"weathered_oak_plank_{k}", 5702, 216, 60, y=-1026 + k * 228, z=110, mat=OAK))
    corners = {}
    for xtag, x in (("front", -2940), ("rear", 2940)):
        for ytag, y in (("left", -1130), ("right", 1130)):
            for ztag, z in (("bottom", 0), ("top", 2413)):
                key = (xtag, ytag, ztag)
                corners[key] = box(f"rusted_iso_casting_{xtag}_{ytag}_{ztag}", 178, 178, 178, x, y, z, STEEL)
    parts.extend(corners.values())
    for tag, sy in (("left", -1), ("right", 1)):
        parts.append(box(f"lower_sill_{tag}", 5702, 50, 70, y=sy * 1184, z=110, mat=DARK_RUST))
        parts.append(box(f"open_roof_top_rail_{tag}", 5702, 70, 70, y=sy * 1184, z=2481))
        parts.append(box(f"rusted_side_skin_{tag}", 5702, 30, 2301, y=sy * 1174, z=180, mat=DARK_RUST))
        for k in range(18):
            parts.append(box(f"heavy_side_corrugation_{tag}_{k}", 65, 35, 2240, x=-2650 + k * 312, y=sy * 1201, z=210))
    parts.append(box("rusted_front_bulkhead", 30, 2260, 2301, x=-2974, z=180))
    for k in range(7):
        parts.append(box(f"front_bulkhead_rib_{k}", 35, 65, 2240, x=-3006, y=-900 + k * 300, z=210))
    for k, x in enumerate((-1900, 0, 1900)):
        parts.append(box(f"removable_roof_crossbow_{k}", 90, 2378, 50, x=x, z=2541, mat=STEEL))
    parts.extend([box("rear_header", 118, 2082, 71, x=2910, z=2481), box("rear_sill", 118, 2082, 70, x=2910, z=110)])
    doors = {}
    for tag, sy in (("left", -1), ("right", 1)):
        leaf = [box(f"cargo_door_{tag}_panel", 70, 1140, 2320, x=2974, y=sy * 575, z=180, mat=DARK_RUST)]
        for k in range(4):
            leaf.append(box(f"cargo_door_{tag}_rib_{k}", 20, 65, 2180, x=3014, y=sy * (150 + k * 270), z=250))
        for k, y in enumerate((sy * 180, sy * 970)):
            with s3d.facets(8):
                leaf.append(s3d.material(s3d.at(s3d.cylinder(f"cargo_door_{tag}_locking_bar_{k}", 38, 2200), x=3000, y=y, z=240), *STEEL))
        doors[tag] = s3d.group(f"door_{tag}_leaf", *leaf)
    s3d.joint("door_left_hinge", doors["left"], on=s3d.bbox(corners[("rear", "left", "bottom")], "+X+Y-Z"), kind="revolute", axis="Z", range=(0, 250))
    s3d.joint("door_right_hinge", doors["right"], on=s3d.bbox(corners[("rear", "right", "bottom")], "+X-Y-Z"), kind="revolute", axis="Z", range=(-250, 0))
    return s3d.assembly("container_20ft_rusted_open_top", *parts, doors["left"], doors["right"])
