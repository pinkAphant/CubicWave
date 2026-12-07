"""wall_interior_doorframe — wainscoted interior doorframe with hinged leaf (3000 x 200 x 3000).

Static 180 mm plaster members (panel_left, panel_right, lintel) at Y in [-80, +100]
leaving a 900 x 2100 clear walkthrough opening; front trim & wainscot strips
joined into 'wainscot_casing' at Y in [-100, -80] (no_collider, zero co-planar
overlap); inward-swinging walnut door leaf with brass handles ('leaf_hinge', 24 kg).
"""
import sand3d as s3d

W, T, H = 3000, 200, 3000
CORE_T = 180
OW, OH = 900, 2100

PLASTER_MAT = ("concrete", "#f3efe6")
TRIM_MAT = ("pine", "#ffffff")
WOOD_MAT = ("walnut", "#73492c")
BRASS_MAT = ("brass", "#d4af37")

PIECE_META = {
    "mass_kg": {"leaf_hinge": 24.0},
    "no_collider": ["wainscot_casing"],
}


def _wainscot_casing():
    """Front door casing, baseboards, chair rails, and wing stiles in Y in [-100, -80]."""
    casing = s3d.material(
        s3d.at(s3d.box("wainscot_casing", 110, 20, OH), x=-505, y=-90, z=0),
        *TRIM_MAT,
    )
    parts = [
        s3d.at(s3d.box("casing_r", 110, 20, OH), x=+505, y=-90, z=0),
        s3d.at(s3d.box("casing_top", 1120, 20, 110), y=-90, z=OH),
    ]
    wing_w = W / 2 - 560  # 940 mm outside the casing
    for sign in (-1, 1):
        wx = sign * (560 + wing_w / 2)
        parts.extend([
            s3d.at(s3d.box("baseboard", wing_w, 18, 160), x=wx, y=-89, z=0),
            s3d.at(s3d.box("chair_rail", wing_w, 18, 80), x=wx, y=-89, z=900),
            s3d.at(s3d.box("rail_b", wing_w, 14, 80), x=wx, y=-87, z=160),
            s3d.at(s3d.box("rail_t", wing_w, 14, 80), x=wx, y=-87, z=820),
            s3d.at(s3d.box("stile_out", 80, 16, 740),
                   x=sign * 1460, y=-88, z=160),
            s3d.at(s3d.box("stile_mid", 80, 16, 740),
                   x=sign * 1030, y=-88, z=160),
        ])
    for part in parts:
        casing = s3d.join(casing, s3d.material(part, *TRIM_MAT))
    return casing


def _door_leaf():
    """900 x 44 x 2090 paneled walnut door leaf with dual-sided brass lever handles."""
    wood = s3d.material(
        s3d.at(s3d.box("wood", 130, 44, 2090), x=-385, y=0, z=0),
        *WOOD_MAT,
    )
    for part in (
        s3d.at(s3d.box("stile_r", 130, 44, 2090), x=+385, y=0, z=0),
        s3d.at(s3d.box("rail_bot", 640, 44, 220), y=0, z=0),
        s3d.at(s3d.box("rail_mid", 640, 44, 160), y=0, z=940),
        s3d.at(s3d.box("rail_top", 640, 44, 180), y=0, z=1910),
        s3d.at(s3d.box("panel_lo", 640, 32, 720), y=0, z=220),
        s3d.at(s3d.box("panel_hi", 640, 32, 810), y=0, z=1100),
    ):
        wood = s3d.join(wood, s3d.material(part, *WOOD_MAT))

    handle = s3d.material(
        s3d.at(s3d.box("handle", 44, 6, 140), x=365, y=-25, z=950),
        *BRASS_MAT,
    )
    for part in (
        s3d.at(s3d.box("plate_b", 44, 6, 140), x=365, y=+25, z=950),
        s3d.at(s3d.box("neck_f", 20, 16, 20), x=365, y=-36, z=1020),
        s3d.at(s3d.box("neck_b", 20, 16, 20), x=365, y=+36, z=1020),
        s3d.at(s3d.box("lever_f", 110, 14, 18), x=320, y=-51, z=1021),
        s3d.at(s3d.box("lever_b", 110, 14, 18), x=320, y=+51, z=1021),
    ):
        handle = s3d.join(handle, s3d.material(part, *BRASS_MAT))

    leaf = s3d.group("door_leaf", wood, handle)
    return s3d.at(leaf, x=-OW / 2, y=-20, z=0, anchor="-X-Z")


def build():
    side = (W - OW) / 2
    core_y = 100 - CORE_T / 2
    panel_left = s3d.material(
        s3d.at(s3d.box("panel_left", side, CORE_T, H),
               x=-(W / 2 - side / 2), y=core_y),
        *PLASTER_MAT,
    )
    panel_right = s3d.material(
        s3d.at(s3d.box("panel_right", side, CORE_T, H),
               x=+(W / 2 - side / 2), y=core_y),
        *PLASTER_MAT,
    )
    lintel = s3d.material(
        s3d.at(s3d.box("lintel", OW, CORE_T, H - OH), y=core_y, z=OH),
        *PLASTER_MAT,
    )
    wainscot_casing = _wainscot_casing()
    door_leaf = _door_leaf()
    s3d.joint("leaf_hinge", door_leaf, on=s3d.bbox(panel_left, "+X-Z"),
              axis="Z", range=(0, 90))
    return s3d.assembly(
        "wall_interior_doorframe",
        panel_left, panel_right, lintel, wainscot_casing, door_leaf,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_interior_doorframe_3x3.glb")
