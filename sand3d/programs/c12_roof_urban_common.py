"""Shared geometry for the WO-C12-020 urban roof kit.

All dimensions are authored in millimetres, Z up.  Every opening is modeled by
separate static members; no doorway or roof opening relies on a texture.
"""
import math
import sand3d as s3d

CONCRETE = ("concrete", "#b9b7ad")
DARK = ("painted_metal", "#343d43")
METAL = ("aluminium", "#aeb9bd")
GLASS = ("glass", "#77b9c9")
WOOD = ("pine", "#9b805b")
RUBBER = ("rubber", "#20282b")


def box(name, w, d, h, x=0, y=0, z=0, mat=CONCRETE):
    signature = repr((name, w, d, h, x, y, z)).encode()
    suffix = __import__("hashlib").blake2s(signature, digest_size=4).hexdigest()
    return s3d.material(s3d.at(s3d.box(f"{name}_{suffix}", w, d, h), x=x, y=y, z=z), *mat)


def square():
    slab = box("roof_slab", 3000, 3000, 200)
    # Two recessed drainage lanes are geometry, not a painted decal.
    drains = [box("drain", 120, 3000, 30, x=x, z=170, mat=DARK) for x in (-1200, 1200)]
    return s3d.assembly("c12_roof_urban_square_3x3", slab, *drains)


def triangle():
    h = 1500 * math.sqrt(3)
    slab = s3d.material(s3d.extrude(
        "roof_triangle", s3d.poly([(-1500, -h / 2), (1500, -h / 2), (0, h / 2)]), 200
    ), *CONCRETE)
    return s3d.assembly("c12_roof_urban_triangle_3m", slab)


def parapet():
    wall = box("parapet", 3000, 200, 1000)
    # Two 150 mm high through-scuppers leave a genuine drainage path.
    wall = s3d.cut(wall, *[
        s3d.at(s3d.box("scupper", 180, 260, 150), x=x, z=0) for x in (-1050, 1050)
    ])
    return s3d.assembly("c12_roof_urban_parapet_3m", wall)


def coping():
    return s3d.assembly("c12_roof_urban_coping_3m",
                        box("coping", 3000, 280, 80, mat=METAL))


def walkway():
    parts = [box("walkway_support", 3000, 1000, 40, mat=DARK)]
    for i in range(10):
        parts.append(box("walkway_paver", 285, 960, 30,
                         x=-1350 + i * 300, z=40, mat=CONCRETE))
    return s3d.assembly("c12_roof_urban_walkway_3x1", *parts)


def hvac_curb():
    parts = [
        box("curb_front", 3000, 180, 450, y=-1410, mat=DARK),
        box("curb_back", 3000, 180, 450, y=1410, mat=DARK),
        box("curb_left", 180, 2640, 450, x=-1410, mat=DARK),
        box("curb_right", 180, 2640, 450, x=1410, mat=DARK),
    ]
    return s3d.assembly("c12_roof_urban_hvac_curb_3x3", *parts)


def hvac():
    parts = [box("hvac_case", 2400, 2400, 1050, mat=METAL),
             box("hvac_top", 2500, 2500, 100, z=1050, mat=DARK)]
    for x in (-600, 600):
        parts.append(box("fan_housing", 800, 800, 120, x=x, z=1150, mat=RUBBER))
        for y in (-240, 0, 240):
            parts.append(box("fan_grille", 700, 35, 25, x=x, y=y, z=1270, mat=METAL))
    return s3d.assembly("c12_roof_urban_hvac_3x3", *parts)


def skylight():
    parts = [
        box("skylight_front", 3000, 180, 500, y=-1410, mat=DARK),
        box("skylight_back", 3000, 180, 500, y=1410, mat=DARK),
        box("skylight_left", 180, 2640, 500, x=-1410, mat=DARK),
        box("skylight_right", 180, 2640, 500, x=1410, mat=DARK),
        box("skylight_glass", 2640, 2640, 40, z=460, mat=GLASS),
        box("skylight_mullion", 60, 2640, 60, z=500, mat=METAL),
        box("skylight_mullion_cross", 2640, 60, 60, z=500, mat=METAL),
    ]
    return s3d.assembly("c12_roof_urban_skylight_3x3", *parts)


def hatch():
    # 1200 x 1500 clear roof opening, with four independent colliders.
    parts = [
        box("hatch_left", 900, 3000, 200, x=-1050),
        box("hatch_right", 900, 3000, 200, x=1050),
        box("hatch_front", 1200, 750, 200, y=-1125),
        box("hatch_back", 1200, 750, 200, y=1125),
        box("hatch_hinge_bar", 1200, 60, 50, y=-750, z=150, mat=METAL),
    ]
    leaf = box("hatch_leaf", 1180, 1480, 60, y=0, z=140, mat=DARK)
    s3d.joint("roof_hatch_hinge", leaf, on=s3d.bbox(parts[2], "+Y+Z"),
              axis="X", range=(0, 95))
    return s3d.assembly("c12_roof_urban_hatch_3x3", *parts, leaf)


def access():
    """Six-metre access cassette: lower stair, perforated roof, upper bulkhead.

    The 1200 mm stair rises 3000 mm in ten 300 mm risers.  Its entire plan is
    absent from the roof slab.  At the top the user steps onto the 1500 mm side
    landing and turns to the outward-swinging side door.
    """
    parts = []
    for i in range(10):
        # Match the tower's open stair well while retaining the base datum.
        parts.append(box("access_stair", 1200, 300, 300 if i == 0 else 80,
                         x=-600, y=-1350 + i * 300, z=0 if i == 0 else 300 * i + 220, mat=CONCRETE))
    # Roof datum is Z=3000; the stair shaft is never capped.
    parts += [
        box("roof_landing_right", 1500, 3000, 200, x=750, z=2800),
        box("roof_edge_left", 300, 3000, 200, x=-1350, z=2800),
        box("bulkhead_front", 3000, 100, 3000, y=-1450, z=3000),
        box("bulkhead_back", 3000, 100, 3000, y=1450, z=3000),
        box("bulkhead_left", 100, 2800, 3000, x=-1450, z=3000),
        # Right side has a 900 mm clear door at Y=450..1350.
        box("door_jamb_front", 100, 1950, 3000, x=1450, y=-525, z=3000),
        box("door_jamb_back", 100, 150, 3000, x=1450, y=1425, z=3000),
        box("door_lintel", 100, 900, 900, x=1450, y=900, z=5100),
        box("bulkhead_cap", 3000, 3000, 150, z=5850, mat=DARK),
    ]
    leaf = box("roof_door_leaf", 40, 880, 2080, x=1470, y=900, z=3010, mat=DARK)
    handle = box("roof_door_handle", 50, 30, 160, x=1435, y=1240, z=3950, mat=METAL)
    leaf = s3d.group("roof_door", leaf, handle)
    s3d.joint("roof_access_door", leaf,
              on=s3d.bbox(parts[15], "+X+Y-Z"), axis="Z", range=(0, 95))
    return s3d.assembly("c12_roof_urban_access_3x3", *parts, leaf)


def drain():
    parts = [box("drain_body", 300, 300, 180, mat=DARK)]
    for x in (-100, -50, 0, 50, 100):
        parts.append(box("drain_grate", 20, 280, 25, x=x, z=180, mat=METAL))
    return s3d.assembly("c12_roof_urban_drain", *parts)
