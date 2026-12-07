"""C12 3000x250x3000 mm rear walk-out basement exterior wall seated at z=0: poured concrete (#848582) lower retaining piers, pine (#d9d3c4) upper lap siding over concrete lintel, clear 950x2100 mm walkthrough opening built from separate jamb/lintel members, aluminium (#b8bec4) threshold sill, and a real insulated painted_metal (#384858) 6-panel steel door leaf with upper glass (#9fd2ee) lite and brushed_steel lever handle hinged via s3d.joint('bsmt_walkout_door_hinge', leaf, kind='revolute', axis='Z', range=(0, 105)).
"""
import sand3d as s3d

CONCRETE = ("concrete", "#848582")
LINTEL = ("concrete", "#9e9f9b")
SILVER = ("aluminium", "#b8bec4")
PINE = ("pine", "#d9d3c4")
STEEL = ("painted_metal", "#384858")
GLASS = ("glass", "#9fd2ee")
DARK = ("painted_metal", "#242b34")

PIECE_META = {
    "mass_kg": {"bsmt_walkout_door_hinge": 36.0},
    "no_collider": ["bsmt_walkout_door_leaf"],
}


def build():
    pier_l = s3d.material(
        s3d.at(s3d.box("bsmt_walkout_door_pier_l", 300, 220, 1600), x=-1350, y=0, z=0),
        *CONCRETE,
    )
    pier_r = s3d.material(
        s3d.at(s3d.box("bsmt_walkout_door_pier_r", 300, 220, 1600), x=1350, y=0, z=0),
        *CONCRETE,
    )
    lintel = s3d.material(
        s3d.at(s3d.box("bsmt_walkout_door_lintel", 2400, 220, 1400), x=0, y=0, z=1600),
        *LINTEL,
    )
    jamb_l = s3d.material(
        s3d.at(s3d.box("bsmt_walkout_door_jamb_l", 220, 220, 2100), x=-455, y=0, z=0),
        *CONCRETE,
    )
    jamb_r = s3d.material(
        s3d.at(s3d.box("bsmt_walkout_door_jamb_r", 220, 220, 2100), x=455, y=0, z=0),
        *CONCRETE,
    )
    header = s3d.material(
        s3d.at(s3d.box("bsmt_walkout_door_header", 950, 220, 220), x=0, y=0, z=2100),
        *LINTEL,
    )
    sill = s3d.material(
        s3d.at(s3d.box("bsmt_walkout_door_sill", 950, 220, 80), x=0, y=0, z=0),
        *SILVER,
    )
    panel_0 = s3d.material(
        s3d.at(s3d.box("bsmt_walkout_door_panel_0", 150, 220, 2020), x=-405, y=0, z=80),
        *STEEL,
    )
    panel_1 = s3d.material(
        s3d.at(s3d.box("bsmt_walkout_door_panel_1", 150, 220, 2020), x=-225, y=0, z=80),
        *STEEL,
    )
    panel_2 = s3d.material(
        s3d.at(s3d.box("bsmt_walkout_door_panel_2", 150, 220, 2020), x=-55, y=0, z=80),
        *STEEL,
    )
    panel_3 = s3d.material(
        s3d.at(s3d.box("bsmt_walkout_door_panel_3", 150, 220, 2020), x=115, y=0, z=80),
        *STEEL,
    )
    panel_4 = s3d.material(
        s3d.at(s3d.box("bsmt_walkout_door_panel_4", 150, 220, 2020), x=295, y=0, z=80),
        *STEEL,
    )
    panel_5 = s3d.material(
        s3d.at(s3d.box("bsmt_walkout_door_panel_5", 150, 220, 2020), x=475, y=0, z=80),
        *STEEL,
    )
    glass = s3d.material(
        s3d.at(s3d.box("bsmt_walkout_door_glass", 10, 120, 1940), x=0, y=0, z=130),
        *GLASS,
        opacity=0.45,
    )
    handle_bar = s3d.material(
        s3d.at(s3d.box("bsmt_walkout_door_handle_bar", 220, 28, 28), x=0, y=0, z=2040),
        *DARK,
    )
    door_leaf = s3d.group(
        "bsmt_walkout_door_leaf",
        panel_0,
        panel_1,
        panel_2,
        panel_3,
        panel_4,
        panel_5,
        glass,
        handle_bar,
    )
    s3d.joint(
        "bsmt_walkout_door_hinge",
        door_leaf,
        on=s3d.bbox(jamb_l, "+X-Z"),
        kind="revolute",
        axis="Z",
        range=(0, 105),
    )
    return s3d.assembly(
        "c12_rambler_bsmt_wall_walkout_door_3x3",
        pier_l,
        pier_r,
        lintel,
        jamb_l,
        jamb_r,
        header,
        sill,
        door_leaf,
    )
