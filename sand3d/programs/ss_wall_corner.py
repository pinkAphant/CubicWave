"""ss_wall_corner — C12 station L-corner: 3000 x 3000 x 3000, trimesh colliders.

corner_wall_x 2800 x 200 x 3000 (x -1300..1500, y -1400) and corner_wall_y
200 x 2800 x 3000 (x -1400, y -1300..1500) meet flush; the orange
corner_stanchion 200 x 200 x 3000 fills x [-1500,-1300] x y [-1500,-1300]
with its outer arris chamfered 12 mm — a pre-chamfered pentagon outline, so
the envelope lands exact with no booleans.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
ORANGE = ("painted_metal", "#D85A2A")

CH = 12


def build():
    wall_x = s3d.material(s3d.at(s3d.box("corner_wall_x", 2800, 200, 3000), x=100, y=-1400),
                          *CHALK, roughness=0.9)
    wall_y = s3d.material(s3d.at(s3d.box("corner_wall_y", 200, 2800, 3000), x=-1400, y=100),
                          *CHALK, roughness=0.9)
    stanchion = s3d.material(
        s3d.extrude("corner_stanchion",
                    s3d.poly([(-1500 + CH, -1500), (-1300, -1500), (-1300, -1300),
                              (-1500, -1300), (-1500, -1500 + CH)]), 3000),
        *ORANGE)

    return s3d.assembly("ss_wall_corner", wall_x, wall_y, stanchion)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_wall_corner_3x3.glb")
