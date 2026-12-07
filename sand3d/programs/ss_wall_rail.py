"""ss_wall_rail — 3000 x 200 x 1000 wall guard rail.

Two slate posts 100 x 200 x 1000 at x +/-[1400,1500]; a steel top rail
2800 x 60 x 80 (z 920..1000, y -30..30) and an orange mid rail 2800 x 40 x 40
(z 500..540) span between the post faces so no rail/post faces are coplanar.
Four parts, no cuts.
"""
import sand3d as s3d

SLATE = ("painted_metal", "#23282D")
STEEL = ("steel", "#a8abb0")
ORANGE = ("painted_metal", "#D85A2A")


def build():
    post_l = s3d.material(s3d.at(s3d.box("rail_post_l", 100, 200, 1000), x=-1450), *SLATE)
    post_r = s3d.material(s3d.at(s3d.box("rail_post_r", 100, 200, 1000), x=1450), *SLATE)
    rail_top = s3d.material(s3d.at(s3d.box("rail_top", 2800, 60, 80), z=920), *STEEL)
    rail_mid = s3d.material(s3d.at(s3d.box("rail_mid", 2800, 40, 40), z=500), *ORANGE)

    return s3d.assembly("ss_wall_rail", post_l, post_r, rail_top, rail_mid)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_wall_rail_3x0.2x1.glb")
