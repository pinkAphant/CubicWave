"""wall_clubhouse_door_3x3 — clubhouse walkthrough entrance with Z-braced peephole door (3000 x 240 x 3000).

Static 200 mm timber members (panel_left, panel_right, lintel) in Y in [-100, +100]
framing a 900 x 2100 clear walkthrough opening; proud -Y exterior reclaimed plank
cladding & hand-painted header signboard reaching Y = -140 (in no_collider);
hinged Z-braced wood clubhouse door ('leaf_hinge', revolute Z, range=(0, 90),
mass 26.0 kg) with a peephole slot cut through the leaf.
"""
import sand3d as s3d

W, CORE_T, H = 3000, 200, 3000
OW, OH = 900, 2100

CORE_MAT = ("oak", "#6e4c2e")
PINE_MAT = ("pine", "#8c6239")
RED_MAT = ("pine", "#a8382b")
TEAL_MAT = ("pine", "#3b7a75")
OCHRE_MAT = ("pine", "#c49a52")
DOOR_MAT = ("walnut", "#784e2d")
BRACE_MAT = ("pine", "#9e7144")
IRON_MAT = ("painted_metal", "#332e2a")

PIECE_META = {
    "mass_kg": {"leaf_hinge": 26.0},
    "no_collider": [
        "clubhouse_trim",
        "trim_pine",
        "trim_red",
        "trim_teal",
        "trim_ochre",
    ],
}


def _trim_parts():
    """Proud -Y exterior jamb posts, header sign board, and mismatched cladding in Y in [-140, -100]."""
    buckets = {
        "clubhouse_trim": (DOOR_MAT, []),
        "trim_pine": (PINE_MAT, []),
        "trim_red": (RED_MAT, []),
        "trim_teal": (TEAL_MAT, []),
        "trim_ochre": (OCHRE_MAT, []),
    }

    def add(key, w, ty, h, x, y, z):
        mat, items = buckets[key]
        bname = key if not items else f"{key}_{len(items)}"
        items.append(s3d.material(s3d.at(s3d.box(bname, w, ty, h), x=x, y=y, z=z), *mat))

    # Heavy proud doorway jamb posts & signboard frame reaching Y = -140 (ty=40, y=-120)
    add("clubhouse_trim", 130, 40, OH + 140, -515, -120, 0)
    add("clubhouse_trim", 130, 40, OH + 140, +515, -120, 0)
    add("clubhouse_trim", 1000, 40, 36, 0, -120, OH + 470)
    add("clubhouse_trim", 1000, 40, 36, 0, -120, OH + 154)

    # Barn-red header lintel beam & crate-ochre clubhouse signboard plaque
    add("trim_red", 1220, 40, 150, 0, -120, OH)
    add("trim_ochre", 960, 40, 276, 0, -120, OH + 192)

    # Outer corner battens reaching X = +/-1500 and Y = -140
    add("trim_pine", 120, 40, H, -1440, -120, 0)
    add("trim_pine", 120, 40, H, +1440, -120, 0)

    # Reclaimed horizontal siding planks on left and right wings
    keys = ("trim_pine", "trim_ochre", "trim_red", "trim_teal")
    wing_w = 1376 - 584  # 792 mm
    for idx, zb in enumerate(range(0, 2800, 250)):
        ty_l = 30 if (idx % 2 == 0) else 36
        ty_r = 36 if (idx % 2 == 0) else 30
        add(keys[idx % 4], wing_w, ty_l, 242, -980, -100 - ty_l / 2.0, zb)
        add(keys[(idx + 2) % 4], wing_w, ty_r, 242, +980, -100 - ty_r / 2.0, zb)

    out = []
    for key in ("clubhouse_trim", "trim_pine", "trim_red", "trim_teal", "trim_ochre"):
        _, items = buckets[key]
        joined = items[0]
        for p in items[1:]:
            joined = s3d.join(joined, p)
        out.append(joined)
    return out


def _door_leaf():
    """900 x 56 x 2090 Z-braced wood clubhouse door leaf with peephole cutout slot."""
    slab = s3d.at(s3d.box("door_slab", 892, 44, 2080), x=0, y=0, z=0)
    # Cut a 260 x 110 mm clubhouse peephole viewing slot at eye level (Z in [1420, 1530])
    peep_cutter = s3d.at(s3d.box("peep_cut", 260, 80, 110), x=0, y=0, z=1420)
    slab = s3d.material(s3d.cut(slab, peep_cutter), *DOOR_MAT)

    # Z-brace ledgers (top, middle, bottom horizontal rails + stepped diagonal Z-brace)
    braces = s3d.material(
        s3d.at(s3d.box("ledge_bot", 860, 60, 160), x=0, y=0, z=140),
        *BRACE_MAT,
    )
    brace_parts = [
        s3d.at(s3d.box("ledge_mid", 860, 60, 150), x=0, y=0, z=980),
        s3d.at(s3d.box("ledge_top", 860, 60, 160), x=0, y=0, z=1840),
        s3d.at(s3d.box("diag_lo_1", 240, 56, 170), x=-240, y=0, z=302),
        s3d.at(s3d.box("diag_lo_2", 240, 56, 170), x=-80, y=0, z=474),
        s3d.at(s3d.box("diag_lo_3", 240, 56, 170), x=+80, y=0, z=646),
        s3d.at(s3d.box("diag_lo_4", 240, 56, 160), x=+240, y=0, z=818),
        s3d.at(s3d.box("peep_brow", 340, 64, 35), x=0, y=0, z=1532),
        s3d.at(s3d.box("peep_sill", 340, 64, 35), x=0, y=0, z=1383),
    ]
    for p in brace_parts:
        braces = s3d.join(braces, s3d.material(p, *BRACE_MAT))

    # Iron strap hinges and latch handle
    hardware = s3d.material(
        s3d.at(s3d.box("strap_hinge_b", 380, 68, 56), x=-250, y=0, z=190),
        *IRON_MAT,
    )
    for p in (
        s3d.at(s3d.box("strap_hinge_t", 380, 68, 56), x=-250, y=0, z=1890),
        s3d.at(s3d.box("latch_bar", 140, 74, 42), x=+320, y=0, z=1035),
    ):
        hardware = s3d.join(hardware, s3d.material(p, *IRON_MAT))

    leaf = s3d.group("door_leaf", slab, braces, hardware)
    return s3d.at(leaf, x=-OW / 2, y=-20, z=0, anchor="-X-Z")


def build():
    side = (W - OW) / 2  # 1050 mm
    panel_left = s3d.material(
        s3d.at(s3d.box("panel_left", side, CORE_T, H),
               x=-(W / 2 - side / 2), y=0, z=0),
        *CORE_MAT,
    )
    panel_right = s3d.material(
        s3d.at(s3d.box("panel_right", side, CORE_T, H),
               x=+(W / 2 - side / 2), y=0, z=0),
        *CORE_MAT,
    )
    lintel = s3d.material(
        s3d.at(s3d.box("lintel", OW, CORE_T, H - OH), x=0, y=0, z=OH),
        *CORE_MAT,
    )
    door_leaf = _door_leaf()
    s3d.joint("leaf_hinge", door_leaf, on=s3d.bbox(panel_left, "+X-Z"),
              axis="Z", range=(0, 90))
    return s3d.assembly(
        "wall_clubhouse_door_3x3",
        panel_left,
        panel_right,
        lintel,
        *_trim_parts(),
        door_leaf,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_clubhouse_door_3x3.glb")
