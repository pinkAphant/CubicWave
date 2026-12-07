"""wall_stucco_pastel — sunlit peach stucco wall with terracotta accents (3000 x 200 x 3000).

180 mm warm-peach stucco core flush at Y = +100 mm; terracotta base plinth, proud
dado trim band, and front-chamfered cream coping occupying Y in [-100, -80] with
zero co-planar overlap and flush X = +/-1500 module seams.
"""
import sand3d as s3d

W, T, H = 3000, 200, 3000
CORE_T = 180
RELIEF_T = T - CORE_T

STUCCO_MAT = ("concrete", "#f5dcc0")
PLINTH_MAT = ("concrete", "#c46d53")
DADO_MAT = ("concrete", "#d87a5e")
COPING_MAT = ("concrete", "#f9ead6")


def _coping():
    """200 mm tall coping spanning Y in [-100, -80] with chamfered front edges."""
    z0, z1 = H - 200, H
    pts = [
        (z0, -80),
        (z1, -80),
        (z1, -86),
        (z1 - 14, -100),
        (z0 + 6, -100),
        (z0, -94),
    ]
    cap = s3d.extrude("coping", s3d.poly(pts), W)
    cap = s3d.at(cap, x=W / 2, y=0, z=0, ry=-90)
    return s3d.material(cap, *COPING_MAT)


def build():
    stucco_wall = s3d.material(
        s3d.at(s3d.box("stucco_wall", W, CORE_T, H), y=100 - CORE_T / 2),
        *STUCCO_MAT,
    )
    rel_y = -100 + RELIEF_T / 2
    plinth = s3d.material(
        s3d.at(s3d.box("plinth", W, RELIEF_T, 260), y=rel_y, z=0),
        *PLINTH_MAT,
    )
    dado_band = s3d.material(
        s3d.at(s3d.box("dado_band", W, RELIEF_T, 120), y=rel_y, z=900),
        *DADO_MAT,
    )
    coping = _coping()
    return s3d.assembly(
        "wall_stucco_pastel", stucco_wall, plinth, dado_band, coping
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_stucco_pastel_3x3.glb")
