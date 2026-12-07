"""Teal container diner with a true serving aperture, entry, and hinged hatch."""
import sand3d as s3d

L, W, H = 6058, 2780, 2680
TEAL = ("painted_metal", "#287f7d")
STEEL = ("steel", "#59666a")
PINE = ("pine", "#c39155")
BIRCH = ("birch", "#ddd2ae")
GLASS = ("glass", "#a9d3d5")
LIGHT = ("light", "#ffd99a")


def box(name, w, d, h, x=0, y=0, z=0, mat=TEAL):
    return s3d.material(s3d.at(s3d.box(name, w, d, h), x=x, y=y, z=z), *mat)


def build():
    parts = [box("container_chassis", 5702, 2600, 110, mat=STEEL)]
    for k in range(11):
        parts.append(box(f"birch_floor_plank_{k}", 5702, 226, 60, y=-1190 + k * 238, z=110, mat=BIRCH))
    corners = {}
    for xtag, x in (("front", -2940), ("rear", 2940)):
        for ytag, y in (("left", -1301), ("right", 1301)):
            for ztag, z in (("bottom", 0), ("top", 2502)):
                key = (xtag, ytag, ztag)
                corners[key] = box(f"shop_corner_{xtag}_{ytag}_{ztag}", 178, 178, 178, x, y, z, STEEL)
    parts.extend(corners.values())
    parts.append(box("rear_wall_skin", 5702, 30, 2332, y=-1345, z=170))
    for k in range(18):
        parts.append(box(f"rear_wall_rib_{k}", 55, 35, 2250, x=-2650 + k * 312, y=-1372, z=210))
    for tag, x in (("front_end", -2974), ("rear_end", 2974)):
        parts.append(box(f"{tag}_skin", 30, 2600, 2332, x=x, z=170))
    parts.append(box("insulated_roof", 5702, 2600, 30, z=2610))
    for k in range(18):
        parts.append(box(f"roof_corrugation_{k}", 55, 2600, 40, x=-2650 + k * 312, z=2640))
    # +Y facade: 3400-wide serving void x=-2550..850 and 920-wide door x=1550..2470.
    facade = [
        box("serving_low_apron", 3400, 30, 850, x=-850, y=1245, z=170),
        box("left_facade_pier", 479, 30, 2050, x=-2789, y=1245, z=170),
        box("center_facade_pier", 700, 30, 2050, x=1200, y=1245, z=170),
        box("right_facade_pier", 559, 30, 2050, x=2749, y=1245, z=170),
        box("continuous_facade_header", 5702, 30, 390, y=1245, z=2220),
    ]
    parts.extend(facade)
    for k in range(11):
        parts.append(box(f"serving_apron_rib_{k}", 55, 35, 760, x=-2400 + k * 300, y=1272, z=210))
    for tag, x, count in (("left", -2870, 1), ("middle", 1200, 2), ("right", 2770, 1)):
        for k in range(count):
            parts.append(box(f"facade_pier_rib_{tag}_{k}", 55, 35, 1880, x=x + k * 300, y=1272, z=210))
    parts.append(box("projecting_pine_customer_ledge", 3600, 420, 70, x=-850, y=1180, z=1020, mat=PINE))
    parts.append(box("birch_back_counter", 4700, 560, 80, x=-200, y=-1000, z=940, mat=BIRCH))
    for x in (-2100, 1700):
        parts.append(box(f"counter_support_{x}", 80, 480, 770, x=x, y=-1000, z=170, mat=BIRCH))
    parts.append(box("warm_overhead_light_bar", 3000, 100, 60, x=-500, y=200, z=2440, mat=LIGHT))
    for x in (-1700, 700):
        parts.append(box(f"light_bar_suspension_{x}", 30, 30, 110, x=x, y=200, z=2500, mat=STEEL))
    hatch_parts = [box("awning_hatch_panel", 3400, 40, 1130, x=-850, y=1245, z=1090)]
    for k in range(11):
        hatch_parts.append(box(f"awning_hatch_corrugation_{k}", 55, 20, 1050, x=-2400 + k * 300, y=1270, z=1120))
    hatch = s3d.group("awning_hatch_leaf", *hatch_parts)
    door_parts = [box("personnel_door_steel_panel", 920, 50, 2060, x=2010, y=1245, z=170, mat=STEEL)]
    door_parts.append(box("personnel_door_glass_pane", 600, 10, 800, x=2010, y=1275, z=1050, mat=GLASS))
    door_parts.append(box("personnel_door_kick_plate", 760, 12, 360, x=2010, y=1276, z=270, mat=TEAL))
    door = s3d.group("side_door_leaf", *door_parts)
    s3d.joint("awning_hatch_hinge", hatch, on=s3d.bbox(facade[-1], "+Y+Z"), kind="revolute", axis="X", range=(0, 95))
    s3d.joint("side_door_hinge", door, on=s3d.bbox(corners[("rear", "right", "bottom")], "+X+Y-Z"), kind="revolute", axis="Z", range=(0, 110))
    return s3d.assembly("container_20ft_shopfront_cutout", *parts, hatch, door)
