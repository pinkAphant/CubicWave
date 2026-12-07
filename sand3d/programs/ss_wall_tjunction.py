"""ss_wall_tjunction — C12 station T-junction: 3000 x 3000 x 3000, trimesh colliders.

tj_spine 3000 x 200 x 3000 at y 0 (Y -100..+100) and tj_spur 200 x 2800 x 3000
at x 0 spanning y 100..2900, flush against the spine's +Y face. Each is a
stacked slate plinth band (z 0..150) under its chalk body (z 150..3000).
No grooves, no cuts.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
SLATE = ("painted_metal", "#23282D")


def build():
    spine_base = s3d.material(s3d.box("tj_spine_base", 3000, 200, 150), *SLATE)
    spine = s3d.material(s3d.at(s3d.box("tj_spine", 3000, 200, 2850), z=150),
                         *CHALK, roughness=0.9)
    spur_base = s3d.material(s3d.at(s3d.box("tj_spur_base", 200, 2800, 150), y=1500), *SLATE)
    spur = s3d.material(s3d.at(s3d.box("tj_spur", 200, 2800, 2850), y=1500, z=150),
                        *CHALK, roughness=0.9)

    return s3d.assembly("ss_wall_tjunction", spine_base, spine, spur_base, spur)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_wall_tjunction_3x3.glb")
