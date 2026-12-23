"""Pine bookshelf seated at z=0: 600x300x900 mm, two sides, back panel, three shelves."""
import sand3d as s3d

PINE = ("pine", "#C89B6A")


def build():
    side_l = s3d.at(s3d.material(s3d.box("side_left", 20, 300, 900), *PINE), x=-290, z=0)
    side_r = s3d.at(s3d.material(s3d.box("side_right", 20, 300, 900), *PINE), x=290, z=0)
    back = s3d.at(s3d.material(s3d.box("back_panel", 560, 12, 880), *PINE), y=144, z=20)
    shelves = []
    for i, z in enumerate((0, 290, 590, 880)):
        shelves.append(s3d.at(s3d.material(s3d.box(f"shelf_{i}", 560, 288, 20), *PINE), z=z))
    return s3d.assembly("app_15eb2d36", side_l, side_r, back, *shelves)
