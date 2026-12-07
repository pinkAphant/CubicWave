"""wall_clubhouse_shutter_3x3 — treefort lookout window wall with prop-open awning shutter (3000 x 240 x 3000).

200 mm structural wall core ('wall_core', Y in [-100, +100], X in [-1500, +1500],
Z in [0, 3000]) with a 1200 x 1000 mm cutout window (X in [-600, 600], Z in [1050, 2050]),
proud exterior reclaimed plank trim & deep lookout sill reaching Y = -140
(in no_collider), and an upward-flipping prop-open wooden awning shutter
('shutter_flap', revolute X, range=(0, 75), mass 14.0 kg) resting at Y in [-140, -100],
Z in [1050, 2050].
"""
import sand3d as s3d

W, CORE_T, H = 3000, 200, 3000
WIN_W, WIN_H = 1200, 1000
WIN_Z0, WIN_Z1 = 1050, 2050

CORE_MAT = ("oak", "#6e4c2e")
PINE_MAT = ("pine", "#8c6239")
RED_MAT = ("pine", "#a8382b")
TEAL_MAT = ("pine", "#3b7a75")
OCHRE_MAT = ("pine", "#c49a52")
SHUTTER_MAT = ("walnut", "#784e2d")
IRON_MAT = ("painted_metal", "#332e2a")

PIECE_META = {
    "mass_kg": {"shutter_flap": 14.0},
    "no_collider": [
        "window_trim",
        "trim_pine",
        "trim_red",
        "trim_teal",
        "trim_ochre",
    ],
}


def _wall_core():
    """200 mm timber wall core in Y in [-100, +100] with 1200 x 1000 mm window opening."""
    base = s3d.at(s3d.box("wall_core", W, CORE_T, H), x=0, y=0, z=0)
    cutter = s3d.at(s3d.box("win_cut", WIN_W, CORE_T + 40, WIN_H), x=0, y=0, z=WIN_Z0)
    return s3d.material(s3d.cut(base, cutter), *CORE_MAT)


def _window_trim_parts():
    """Proud -Y exterior window sill, side casings, and mismatched plank siding in Y in [-140, -100]."""
    buckets = {
        "window_trim": (SHUTTER_MAT, []),
        "trim_pine": (PINE_MAT, []),
        "trim_red": (RED_MAT, []),
        "trim_teal": (TEAL_MAT, []),
        "trim_ochre": (OCHRE_MAT, []),
    }

    def add(key, w, ty, h, x, y, z):
        mat, items = buckets[key]
        bname = key if not items else f"{key}_{len(items)}"
        items.append(s3d.material(s3d.at(s3d.box(bname, w, ty, h), x=x, y=y, z=z), *mat))

    # Lookout window sill shelf & corbels below Z = 1050 (reaching Y = -140)
    add("window_trim", 1480, 40, 90, 0, -120, WIN_Z0 - 95)
    add("window_trim", 90, 36, 110, -560, -118, WIN_Z0 - 208)
    add("window_trim", 90, 36, 110, +560, -118, WIN_Z0 - 208)

    # Outer corner battens reaching X = +/-1500 and Y = -140
    add("trim_pine", 120, 40, H, -1440, -120, 0)
    add("trim_pine", 120, 40, H, +1440, -120, 0)

    # Window side jamb casings & header hood
    add("trim_red", 110, 36, WIN_H + 180, -660, -118, WIN_Z0 - 90)
    add("trim_red", 110, 36, WIN_H + 180, +660, -118, WIN_Z0 - 90)
    add("trim_ochre", 1480, 40, 100, 0, -120, WIN_Z1 + 5)

    # Reclaimed horizontal planks below window (Z in [0, 950]) and above window (Z in [2110, 3000])
    keys = ("trim_pine", "trim_ochre", "trim_teal", "trim_red")
    for idx, zb in enumerate((0, 240, 480, 720)):
        ty = 30 if (idx % 2 == 0) else 36
        add(keys[idx % 4], 2740, ty, 232, 0, -100 - ty / 2.0, zb)
    for idx, zb in enumerate((2120, 2410, 2700)):
        ty = 34 if (idx % 2 == 0) else 28
        add(keys[(idx + 1) % 4], 2740, ty, 285, 0, -100 - ty / 2.0, zb)

    # Side wing planks flanking window (X in [-1375, -720] and [+720, +1375])
    wing_w = 1375 - 720  # 655 mm
    for idx, zb in enumerate((965, 1240, 1515, 1790)):
        add(keys[(idx + 2) % 4], wing_w, 32, 265, -1047.5, -116, zb)
        add(keys[(idx + 3) % 4], wing_w, 32, 265, +1047.5, -116, zb)

    out = []
    for key in ("window_trim", "trim_pine", "trim_red", "trim_teal", "trim_ochre"):
        _, items = buckets[key]
        joined = items[0]
        for p in items[1:]:
            joined = s3d.join(joined, p)
        out.append(joined)
    return out


def _shutter_leaf():
    """1200 x 40 x 1000 mm wooden awning shutter resting in Y in [-140, -100], Z in [1050, 2050]."""
    # Group shutter vertical planks by material color (exported as multi-material mesh under shutter_flap!)
    n_p = 6
    pw = WIN_W / n_p  # 200 mm
    shutter_cols = (TEAL_MAT, PINE_MAT, OCHRE_MAT, TEAL_MAT, RED_MAT, PINE_MAT)
    planks = []
    for i in range(n_p):
        xc = -WIN_W / 2.0 + (i + 0.5) * pw
        planks.append(
            s3d.material(
                s3d.at(s3d.box(f"sp_{i}", pw - 6, 26, WIN_H), x=xc, y=-113, z=WIN_Z0),
                *shutter_cols[i],
            )
        )

    # Exterior horizontal battens reaching exact Y = -140 (Y in [-140, -126])
    battens = s3d.material(
        s3d.at(s3d.box("batten_top", WIN_W, 14, 110), x=0, y=-133, z=WIN_Z1 - 110),
        *SHUTTER_MAT,
    )
    for p in (
        s3d.at(s3d.box("batten_bot", WIN_W, 14, 110), x=0, y=-133, z=WIN_Z0),
        s3d.at(s3d.box("batten_mid", WIN_W - 80, 14, 90), x=0, y=-133, z=WIN_Z0 + 455),
    ):
        battens = s3d.join(battens, s3d.material(p, *SHUTTER_MAT))

    # Top iron strap hinges & bottom pull handle (within Y in [-140, -100])
    hinges = s3d.material(
        s3d.at(s3d.box("hinge_l", 70, 40, 180), x=-440, y=-120, z=WIN_Z1 - 180),
        *IRON_MAT,
    )
    for p in (
        s3d.at(s3d.box("hinge_r", 70, 40, 180), x=+440, y=-120, z=WIN_Z1 - 180),
        s3d.at(s3d.box("pull_handle", 160, 40, 36), x=0, y=-120, z=WIN_Z0 + 35),
    ):
        hinges = s3d.join(hinges, s3d.material(p, *IRON_MAT))

    return s3d.group("shutter_leaf", *planks, battens, hinges)


def build():
    wall_core = _wall_core()
    shutter = _shutter_leaf()
    s3d.joint("shutter_flap", shutter, on=s3d.bbox(wall_core, "-Y+Z"),
              axis="X", range=(0, 75))
    return s3d.assembly(
        "wall_clubhouse_shutter_3x3",
        wall_core,
        *_window_trim_parts(),
        shutter,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_clubhouse_shutter_3x3.glb")
