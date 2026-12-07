"""Brutalist concrete park bandshell with nested acoustic arches and a hinged backstage door."""
import math
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 9000, 6000, 5200
CONCRETE = ("concrete", "#AAA89E")
DARK_CONCRETE = ("concrete", "#777871")
OAK = ("oak", "#604126")
STEEL = ("steel", "#42494D")
LIGHT = ("light", "#FFD58A")


def arch_rib(name, width, height, thickness, yc, base=920):
    outer_rx = width // 2
    inner_rx = outer_rx - thickness
    outer_rz = height - base
    inner_rz = outer_rz - thickness
    pts = []
    for i in range(13):
        a = math.pi - math.pi * i / 12
        pts.append((int(round(outer_rx * math.cos(a))), int(round(base + outer_rz * math.sin(a)))))
    for i in range(13):
        a = math.pi * i / 12
        pts.append((int(round(inner_rx * math.cos(a))), int(round(base + inner_rz * math.sin(a)))))
    return s3d.at(s3d.extrude(name, s3d.poly(pts), 220), y=yc + 110, rx=90)


def build():
    parts = []
    deck_parts = [s3d.at(s3d.box("raised_concrete_stage_central_deck", 5600, 5200, 880), y=400, z=0)]
    oak_parts = [s3d.at(s3d.box("dark_oak_stage_central_floor", 5400, 5000, 40), y=400, z=880)]
    for side in (-1, 1):
        deck_parts.append(s3d.at(s3d.box(f"rear_side_stage_deck_{side}", 1700, 3700, 880), x=side * 3650, y=-350, z=0))
        deck_parts.append(s3d.at(s3d.box(f"outer_front_stage_deck_{side}", 300, 1500, 880), x=side * 4350, y=2250, z=0))
        oak_parts.append(s3d.at(s3d.box(f"rear_side_oak_floor_{side}", 1700, 3500, 40), x=side * 3550, y=-350, z=880))
        oak_parts.append(s3d.at(s3d.box(f"outer_front_oak_floor_{side}", 200, 1500, 40), x=side * 4300, y=2150, z=880))
    parts += [s3d.material(p, *CONCRETE) for p in deck_parts]
    parts += [s3d.material(p, *OAK) for p in oak_parts]
    parts.append(s3d.material(s3d.at(s3d.box("rear_equipment_alcove_foundation", 9000, 800, 920), y=-2600, z=0), *CONCRETE))
    for side in (-1, 1):
        for i in range(3):
            step = s3d.at(s3d.box(f"front_corner_step_{side}_{i}", 1400, 500, 300 + i * 300), x=side * 3500, y=2750 - i * 500, z=0)
            parts.append(s3d.material(step, *DARK_CONCRETE))
    for i, (w, h, y) in enumerate(((5400, 3200, -2500), (6400, 3850, -1250), (7500, 4500, 0), (8600, 5200, 1200))):
        parts.append(s3d.material(arch_rib(f"tapered_acoustic_arch_rib_{i}", w, h, 300, y), *CONCRETE))
    left = s3d.at(s3d.box("rear_wall_left_of_equipment_alcove", 6600, 240, 2280), x=-1200, y=-2880, z=920)
    right = s3d.at(s3d.box("equipment_alcove_right_jamb", 1400, 240, 2280), x=3800, y=-2880, z=920)
    header = s3d.at(s3d.box("equipment_alcove_lintel", 1000, 240, 180), x=2600, y=-2880, z=3020)
    parts += [s3d.material(left, *CONCRETE), s3d.material(right, *CONCRETE), s3d.material(header, *CONCRETE)]
    door = s3d.material(s3d.at(s3d.box("backstage_steel_door_panel", 1000, 40, 2080), x=2600, y=-2910, z=930), *STEEL)
    door_ribs = [s3d.material(s3d.at(s3d.box(f"backstage_door_rib_{i}", 30, 20, 1980), x=2250 + i * 350, y=-2940, z=980), *STEEL) for i in range(3)]
    handle = s3d.material(s3d.wire("backstage_door_pull", [(2250, -2940, 1850), (2250, -2975, 1850), (2250, -2975, 2050), (2250, -2940, 2050)], 30), *STEEL)
    leaf = s3d.group("backstage_door_leaf", door, *door_ribs, handle)
    s3d.joint("backstage_door_hinge", leaf, on=s3d.bbox(right, "-X-Y-Z"), kind="revolute", axis="Z", range=(0, 100))
    parts.append(leaf)
    for i, (y, z, w, hanger) in enumerate(((-2500, 2800, 3000, 240), (-1250, 3450, 3600, 240), (0, 4100, 4200, 240))):
        parts.append(s3d.material(s3d.at(s3d.box(f"ceiling_hung_warm_light_bar_{i}", w, 90, 70), y=y, z=z), *LIGHT))
        for x in (-w // 2 + 200, w // 2 - 200):
            parts.append(s3d.material(s3d.at(s3d.box(f"light_bar_suspension_{i}_{x}", 30, 30, hanger), x=x, y=y, z=z + 60), *STEEL))
    return s3d.assembly("mon_bandshell_concrete_park", *parts)
