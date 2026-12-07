"""ss_wall_recess — 3000 x 200 x 3000 wall with a -Y niche.

One 1200 x 600 niche cut 150 deep into the -Y face (tool 152 deep,
overshooting the face by 2 mm; cavity y -100..+50, z 1200..1800). Slate back
panel 1200 x 20 x 600 stands 2 mm clear of the cut rear face; teal shelf
1160 x 120 x 30 at z 1400..1430 sits 6 mm behind the face with a 2 mm gap to
the panel.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
SLATE = ("painted_metal", "#23282D")
TEAL = ("painted_metal", "#16A89B")


def build():
    wall = s3d.material(s3d.box("wall", 3000, 200, 3000), *CHALK, roughness=0.9)
    wall = s3d.cut(wall, s3d.at(s3d.box("niche_cut", 1200, 152, 600), y=-26, z=1200))

    niche_back = s3d.material(s3d.at(s3d.box("niche_back", 1200, 20, 600), y=38, z=1200),
                              *SLATE)
    niche_shelf = s3d.material(
        s3d.at(s3d.box("niche_shelf", 1160, 120, 30), y=-34, z=1400), *TEAL)

    return s3d.assembly("ss_wall_recess", wall, niche_back, niche_shelf)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_wall_recess_3x0.2x3.glb")
