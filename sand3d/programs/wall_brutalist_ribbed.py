"""Dreamcast tower brutalist ribbed wall: sunlit precast concrete with proud vertical fins.

3000 x 260 x 3000 wall module (Y in [-160, +100], Y_max = +100 interior flush).
Warm concrete slab between base plinth and top coping with two recessed horizontal
shadow joints and six chamfered concrete vertical fins projecting 60 mm toward -Y.
"""
import sand3d as s3d

W, H = 3000, 3000
PLINTH_H, COPING_H = 200, 140
FIN_XS = (-1250, -750, -250, 250, 750, 1250)
SLAB_MAT = ("concrete", "#d9d4c8")
FIN_MAT = ("concrete", "#ebe6db")
TRIM_MAT = ("concrete", "#b8b2a6")


def build():
    core_wall = s3d.material(
        s3d.at(s3d.box("core_wall", W, 200, H - PLINTH_H - COPING_H),
               y=0, z=PLINTH_H),
        *SLAB_MAT,
    )
    grooves = [
        s3d.at(s3d.box("shadow_joint", W + 20, 24, 20), y=-100, z=gz)
        for gz in (1000, 2000)
    ]
    core_wall = s3d.cut(core_wall, *grooves)

    plinth = s3d.material(
        s3d.at(s3d.box("plinth", W, 220, PLINTH_H), y=-10, z=0),
        *TRIM_MAT,
    )
    top_coping = s3d.material(
        s3d.at(s3d.box("top_coping", W, 230, COPING_H), y=-15, z=H - COPING_H),
        *TRIM_MAT,
    )

    fins = []
    for i, cx in enumerate(FIN_XS):
        name = "ribs_vertical" if i == 0 else f"fin_{i}"
        fin = s3d.chamfer(s3d.box(name, 140, 60, H - 4), 12)
        fin = s3d.material(s3d.at(fin, x=cx, y=-130, z=2), *FIN_MAT)
        fins.append(fin)
    ribs_vertical = s3d.join(fins[0], *fins[1:])

    return s3d.assembly("wall_brutalist_ribbed", core_wall, plinth, top_coping,
                        ribs_vertical)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_brutalist_ribbed_3x3.glb")
