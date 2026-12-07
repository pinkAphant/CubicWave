"""C12 3000x3000x3750 mm enclosed glazed mudroom breezeway module with hinged door."""
import sand3d as s3d

SLAB = ("ceramic", "#7D8287")
PINE = ("pine", "#D7D0C1")
BIRCH = ("birch", "#F2EFE8")
GLASS = ("glass", "#9ED0EC")
ROOF_METAL = ("painted_metal", "#373E45")
BRASS = ("brass", "#D0A248")

W, D, H = 3000, 3000, 3750


def build():
    parts = []
    # 200 mm ceramic tiled slab at z=0..200
    slab = s3d.at(s3d.material(s3d.box("breezeway_floor_slab", 3000, 3000, 200), *SLAB), x=0, y=0, z=0)
    parts.append(slab)

    # +Y wall (y=1420) featuring 1800x1400 fixed glass garden picture window over pine knee wall
    knee_y = s3d.at(s3d.material(s3d.box("garden_knee_wall", 3000, 160, 820), *PINE), x=0, y=1420, z=200)
    pier_yl = s3d.at(s3d.material(s3d.box("garden_pier_left", 600, 160, 1400), *PINE), x=-1200, y=1420, z=1020)
    pier_yr = s3d.at(s3d.material(s3d.box("garden_pier_right", 600, 160, 1400), *PINE), x=1200, y=1420, z=1020)
    lintel_y = s3d.at(s3d.material(s3d.box("garden_top_lintel", 3000, 160, 580), *PINE), x=0, y=1420, z=2420)
    pic_glass = s3d.at(s3d.material(s3d.box("garden_picture_glass", 1800, 24, 1400), *GLASS), x=0, y=1420, z=1020)
    parts.extend([knee_y, pier_yl, pier_yr, lintel_y, pic_glass])

    # -Y wall (y=-1420) featuring clear 920x2100 entry opening with separate piers + lintel
    pier_fl = s3d.at(s3d.material(s3d.box("entry_pier_left", 1040, 160, 2100), *PINE), x=-980, y=-1420, z=200)
    pier_fr = s3d.at(s3d.material(s3d.box("entry_pier_right", 1040, 160, 2100), *PINE), x=980, y=-1420, z=200)
    lintel_f = s3d.at(s3d.material(s3d.box("entry_top_lintel", 3000, 160, 700), *PINE), x=0, y=-1420, z=2300)
    parts.extend([pier_fl, pier_fr, lintel_f])

    # Hinged half-lite birch/glass exterior door on `breezeway_door_hinge`
    door_bot = s3d.at(s3d.material(s3d.box("door_lower_panel", 910, 48, 1020), *BIRCH), x=0, y=-1420, z=204)
    door_l = s3d.at(s3d.material(s3d.box("door_stile_left", 120, 48, 1070), *BIRCH), x=-395, y=-1420, z=1224)
    door_r = s3d.at(s3d.material(s3d.box("door_stile_right", 120, 48, 1070), *BIRCH), x=395, y=-1420, z=1224)
    door_top = s3d.at(s3d.material(s3d.box("door_top_rail", 670, 48, 130), *BIRCH), x=0, y=-1420, z=2164)
    door_glass = s3d.at(s3d.material(s3d.box("door_half_lite_glass", 670, 16, 940), *GLASS), x=0, y=-1420, z=1224)
    handle = s3d.at(s3d.material(s3d.box("door_brass_lever", 90, 36, 26), *BRASS), x=360, y=-1454, z=1180)
    door_leaf = s3d.group("breezeway_door_leaf", door_bot, door_l, door_r, door_top, door_glass, handle)

    door_hinge = s3d.joint(
        "breezeway_door_hinge",
        door_leaf,
        on=s3d.bbox(pier_fl, "+X"),
        kind="revolute",
        axis="Z",
        range=(0, 100),
    )
    parts.append(door_hinge)

    # 6:12 painted_metal gabled roof (z=3000..3750, inset on X to avoid coplanar Z-fighting)
    roof_l = s3d.at(
        s3d.material(s3d.box("gable_roof_slope_front", 2990, 1600, 80), *ROOF_METAL),
        x=0, y=-740, z=3300, rx=26,
    )
    roof_r = s3d.at(
        s3d.material(s3d.box("gable_roof_slope_back", 2990, 1600, 80), *ROOF_METAL),
        x=0, y=740, z=3300, rx=-26,
    )
    ridge = s3d.at(s3d.material(s3d.box("gable_ridge_cap", 2980, 160, 90), *ROOF_METAL), x=0, y=0, z=3660)
    parts.extend([roof_l, roof_r, ridge])

    return s3d.assembly("c12_breezeway_enclosed_3x3", *parts)
