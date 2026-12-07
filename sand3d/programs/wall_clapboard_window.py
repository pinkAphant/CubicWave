"""wall_clapboard_window — cream clapboard window wall with shutters (3000 x 240 x 3000).

200 mm cream clapboard core with 1200 x 1200 cut window opening at Z = 900, white
sill/head/jamb casing + inner sash & cross muntins joined into 'win_casing',
translucent glass pane, and twin navy beveled shutters ('shutters', no_collider).
"""
import sand3d as s3d

W, T, H = 3000, 200, 3000
WIN_W, WIN_H, WIN_Z = 1200, 1200, 900

WALL_MAT = ("pine", "#f4ebd9")
TRIM_MAT = ("plastic", "#f7f5ef")
SHUTTER_MAT = ("painted_metal", "#243447")
GLASS_MAT = ("glass", "#89c9ed")

PIECE_META = {"no_collider": ["shutters"]}


def _win_casing():
    """Window sill (to Y=-140), head, jambs, inner sash, and cross muntins."""
    casing = s3d.material(
        s3d.at(s3d.box("win_casing", 1340, 40, 70), y=-120, z=WIN_Z - 50),
        *TRIM_MAT,
    )
    others = [
        s3d.at(s3d.box("head", 1340, 30, 80), y=-115, z=WIN_Z + WIN_H),
        s3d.at(s3d.box("jamb_l", 60, 24, WIN_H - 20),
               x=-630, y=-112, z=WIN_Z + 20),
        s3d.at(s3d.box("jamb_r", 60, 24, WIN_H - 20),
               x=+630, y=-112, z=WIN_Z + 20),
        # Inner sash perimeter framing the 1120 x 1120 glass pane
        s3d.at(s3d.box("sash_l", 40, 60, WIN_H - 20),
               x=-580, y=10, z=WIN_Z + 20),
        s3d.at(s3d.box("sash_r", 40, 60, WIN_H - 20),
               x=+580, y=10, z=WIN_Z + 20),
        s3d.at(s3d.box("sash_b", 1120, 40, 20), y=10, z=WIN_Z + 20),
        s3d.at(s3d.box("sash_t", 1120, 40, 40), y=10, z=WIN_Z + WIN_H - 40),
        # Center cross muntins straddling the 12 mm pane (Y in [+4, +16])
        s3d.at(s3d.box("muntin_v", 36, 32, 1120), y=10, z=WIN_Z + 40),
        s3d.at(s3d.box("muntin_h", 1120, 28, 36), y=10, z=WIN_Z + 582),
    ]
    for part in others:
        casing = s3d.join(casing, s3d.material(part, *TRIM_MAT))
    return casing


def _shutters():
    """Twin beveled navy exterior shutters with twin recessed panels."""
    joined = None
    for sx in (-860, 860):
        slab = s3d.material(
            s3d.at(s3d.box("shutters", 360, 36, 1200), x=sx, y=-118, z=WIN_Z),
            *SHUTTER_MAT,
        )
        slab = s3d.chamfer(slab, 4)
        cuts = [
            s3d.at(s3d.box("panel_lo", 240, 16, 480),
                   x=sx, y=-134, z=WIN_Z + 80),
            s3d.at(s3d.box("panel_hi", 240, 16, 480),
                   x=sx, y=-134, z=WIN_Z + 640),
        ]
        slab = s3d.cut(slab, *cuts)
        joined = slab if joined is None else s3d.join(joined, slab)
    return joined


def build():
    core = s3d.material(s3d.box("core_wall", W, T, H), *WALL_MAT)
    core = s3d.cut(core, s3d.at(s3d.box("win_cut", WIN_W, T + 20, WIN_H), z=WIN_Z))
    win_casing = _win_casing()
    win_glass = s3d.material(
        s3d.at(s3d.box("win_glass", 1120, 12, 1120), y=10, z=WIN_Z + 40),
        *GLASS_MAT,
        opacity=0.45,
    )
    shutters = _shutters()
    return s3d.assembly(
        "wall_clapboard_window", core, win_casing, win_glass, shutters
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_clapboard_window_3x3.glb")
