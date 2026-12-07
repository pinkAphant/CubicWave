"""Bedside cabinet nightstand with top sliding drawer and lower hinged door."""
import sand3d as s3d

WIDTH = 540
DEPTH = 460
HEIGHT = 660
TOP_T = 30
PLINTH_H = 50
PANEL_T = 24
CARCASS_W = 532
CARCASS_D = 418
CARCASS_H = HEIGHT - TOP_T - PLINTH_H  # 580

BIRCH = ("birch", "#E6DFD2")
OAK = ("oak", "#A47647")
BRASS = ("brass", "#C99C3D")


def build():
    # Shift carcass slightly +Y so front knobs at -Y stay within 460mm total depth
    cy = 10
    plinth = s3d.at(
        s3d.material(s3d.box("plinth_base", 500, 390, PLINTH_H), *BIRCH),
        x=0,
        y=cy + 6,
        z=0,
    )

    side_l = s3d.at(
        s3d.material(s3d.box("carcass_left", PANEL_T, CARCASS_D, CARCASS_H), *BIRCH),
        x=-(CARCASS_W // 2 - PANEL_T // 2),
        y=cy,
        z=PLINTH_H,
    )
    side_r = s3d.at(
        s3d.material(s3d.box("carcass_right", PANEL_T, CARCASS_D, CARCASS_H), *BIRCH),
        x=CARCASS_W // 2 - PANEL_T // 2,
        y=cy,
        z=PLINTH_H,
    )
    inner_w = CARCASS_W - 2 * PANEL_T  # 484
    back = s3d.at(
        s3d.material(s3d.box("carcass_back", inner_w, 16, CARCASS_H), *BIRCH),
        x=0,
        y=cy + CARCASS_D // 2 - 8,
        z=PLINTH_H,
    )
    bottom = s3d.at(
        s3d.material(s3d.box("carcass_bottom", inner_w, CARCASS_D - 16, PANEL_T), *BIRCH),
        x=0,
        y=cy - 8,
        z=PLINTH_H,
    )
    mid_shelf = s3d.at(
        s3d.material(s3d.box("carcass_mid_shelf", inner_w, CARCASS_D - 40, 20), *BIRCH),
        x=0,
        y=cy,
        z=260,
    )
    divider = s3d.at(
        s3d.material(s3d.box("carcass_divider", inner_w, CARCASS_D - 16, 22), *BIRCH),
        x=0,
        y=cy - 8,
        z=454,
    )
    top_panel = s3d.at(
        s3d.material(s3d.box("carcass_top_panel", inner_w, CARCASS_D - 16, PANEL_T), *BIRCH),
        x=0,
        y=cy - 8,
        z=606,
    )

    oak_top = s3d.at(
        s3d.material(s3d.chamfer(s3d.box("oak_top_slab", WIDTH, 450, TOP_T), 4), *OAK),
        x=0,
        y=cy - 8,
        z=HEIGHT - TOP_T,
    )

    # Top sliding drawer (cavity z=476..606)
    dr_front_y = cy - CARCASS_D // 2 - 4  # -203
    dr_box_outer = s3d.box("drawer_box_outer", 472, 386, 118)
    dr_box_cut = s3d.at(s3d.box("drawer_box_cut", 444, 358, 108), x=0, y=0, z=14)
    dr_box = s3d.at(
        s3d.material(s3d.cut(dr_box_outer, dr_box_cut), *BIRCH),
        x=0,
        y=cy - 14,
        z=480,
    )
    dr_front = s3d.at(
        s3d.material(s3d.chamfer(s3d.box("drawer_front", 480, 20, 124), 2), *BIRCH),
        x=0,
        y=dr_front_y,
        z=478,
    )
    with s3d.facets(12):
        dr_knob = s3d.at(
            s3d.material(s3d.cylinder("drawer_knob", 24, 18), *BRASS),
            x=0,
            y=dr_front_y - 8,
            z=530,
            rx=90,
        )
    drawer_grp = s3d.group("drawer_top_group", dr_box, dr_front, dr_knob)
    s3d.joint(
        "drawer_top",
        drawer_grp,
        on=s3d.bbox(divider, "-Y+Z"),
        kind="prismatic",
        axis="-Y",
        range=(0, 300),
    )

    # Lower hinged cabinet door
    door_panel = s3d.at(
        s3d.material(s3d.chamfer(s3d.box("cabinet_door_panel", 480, 20, 374), 2), *BIRCH),
        x=0,
        y=dr_front_y,
        z=76,
    )
    with s3d.facets(12):
        door_knob = s3d.at(
            s3d.material(s3d.cylinder("cabinet_door_knob", 24, 18), *BRASS),
            x=-190,
            y=dr_front_y - 8,
            z=395,
            rx=90,
        )
    door_grp = s3d.group("cabinet_door_group", door_panel, door_knob)
    s3d.joint(
        "cabinet_door",
        door_grp,
        on=s3d.bbox(side_r, "-X-Y-Z"),
        kind="revolute",
        axis="-Z",
        range=(0, 105),
    )

    return s3d.assembly(
        "nightstand_cabinet_door_drawer",
        plinth,
        side_l,
        side_r,
        back,
        bottom,
        mid_shelf,
        divider,
        top_panel,
        oak_top,
        drawer_grp,
        door_grp,
    )
