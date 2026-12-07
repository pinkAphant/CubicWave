"""C12 half wall: 3000 x 200 x 1500 masonry wall, railing / jump-up shelf.

180 mm body with recessed panels both faces and a bevelled base, crowned by a
full-thickness 60 mm cap whose top edge is chamfered — the 200 mm shelf a
character stands on to jump the seam.
"""
import sand3d as s3d

W, T, H = 3000, 200, 1500
BODY_T, CAP_H = 180, 60
CONCRETE = ("concrete", "#8f8a7e")


def build():
    body = s3d.material(s3d.box("body", W, BODY_T, H - CAP_H), *CONCRETE)
    s3d.chamfer(body, 12, "bottom side")
    body = s3d.cut(body, s3d.at(s3d.box("panel", 2600, 140, 1100), z=170))
    cap = s3d.material(s3d.at(s3d.box("cap", W, T, CAP_H), z=H - CAP_H), *CONCRETE)
    s3d.chamfer(cap, 12, "top side")
    return s3d.assembly("half_wall_3x1500", body, cap)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_half_3x1500x200mm.glb")
