"""wall_interior_wainscot — cream plaster interior wall with wainscoting (3000 x 200 x 3000).

180 mm cream plaster core flush at Y = +100 mm; crisp white baseboard and chair
rail at Y in [-100, -80]; lower wainscoting stiles, rails, and raised bay panels
joined into 'wainscot_trim' (no_collider).
"""
import sand3d as s3d

W, T, H = 3000, 200, 3000
CORE_T = 180
BASE_H, CHAIR_Z, CHAIR_H = 160, 900, 80

PLASTER_MAT = ("concrete", "#f3efe6")
TRIM_MAT = ("pine", "#ffffff")
WAINSCOT_MAT = ("pine", "#e2ddd1")

PIECE_META = {"no_collider": ["wainscot_trim"]}


def _wainscot():
    """5 vertical stiles, top/bottom mid rails, and 4 raised bay panels."""
    stile_h = CHAIR_Z - BASE_H
    trim = None
    for sx in (-1460, -730, 0, 730, 1460):
        st = s3d.material(
            s3d.at(s3d.box("wainscot_trim", 80, 16, stile_h),
                   x=sx, y=-88, z=BASE_H),
            *WAINSCOT_MAT,
        )
        trim = st if trim is None else s3d.join(trim, st)
    for rz in (BASE_H, CHAIR_Z - 80):
        rail = s3d.material(
            s3d.at(s3d.box("rail", W, 14, 80), y=-87, z=rz),
            *WAINSCOT_MAT,
        )
        trim = s3d.join(trim, rail)
    for px in (-1095, -365, 365, 1095):
        panel = s3d.material(
            s3d.at(s3d.box("panel", 520, 8, 460), x=px, y=-84, z=300),
            *WAINSCOT_MAT,
        )
        trim = s3d.join(trim, panel)
    return trim


def build():
    plaster_core = s3d.material(
        s3d.at(s3d.box("plaster_core", W, CORE_T, H), y=100 - CORE_T / 2),
        *PLASTER_MAT,
    )
    baseboard = s3d.material(
        s3d.at(s3d.box("baseboard", W, 20, BASE_H), y=-90, z=0),
        *TRIM_MAT,
    )
    chair_rail = s3d.material(
        s3d.at(s3d.box("chair_rail", W, 20, CHAIR_H), y=-90, z=CHAIR_Z),
        *TRIM_MAT,
    )
    wainscot_trim = _wainscot()
    return s3d.assembly(
        "wall_interior_wainscot",
        plaster_core, baseboard, chair_rail, wainscot_trim,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_interior_wainscot_3x3.glb")
