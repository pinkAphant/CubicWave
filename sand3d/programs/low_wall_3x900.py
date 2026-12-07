"""C12 low wall: 3000 x 200 x 900 masonry parapet / balcony / shooting wall.

180 mm body with recessed panels both faces and a bevelled base, crowned by a
full-thickness 60 mm cap with a chamfered top edge — 900 mm reads as cover.
"""
import sand3d as s3d

W, T, H = 3000, 200, 900
BODY_T, CAP_H = 180, 60
CONCRETE = ("concrete", "#8f8a7e")


def build():
    body = s3d.material(s3d.box("body", W, BODY_T, H - CAP_H), *CONCRETE)
    s3d.chamfer(body, 12, "bottom side")
    body = s3d.cut(body, s3d.at(s3d.box("panel", 2600, 140, 560), z=140))
    cap = s3d.material(s3d.at(s3d.box("cap", W, T, CAP_H), z=H - CAP_H), *CONCRETE)
    s3d.chamfer(cap, 12, "top side")
    return s3d.assembly("low_wall_3x900", body, cap)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_low_3x900x200mm.glb")
