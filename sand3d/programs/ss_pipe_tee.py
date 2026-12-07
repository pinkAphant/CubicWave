"""ss_pipe_tee — 1000 x 1000 x 200 three-way coolant T in the X-Z plane.

Chalk octagon OD 196: the run axis z=+98 spans x in [-500, 500] (z in [0, 196]),
the branch axis x=0 spans z in [98, 1000] (x in [-98, 98]). Slate OD 200 x 80
flanges close both run ends (axis z=+100) and the branch top (axis x=0); an
orange OD 200 x 60 band rides the branch at z in [620, 680]. Envelope exactly
[1000, 200, 1000] authored, floor-seated.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
SLATE = ("painted_metal", "#23282D")
ORANGE = ("painted_metal", "#D85A2A")


def build():
    tee_run = s3d.material(
        s3d.sweep("tee_run", s3d.polygon(8, 196), [(-500, 0, 98), (500, 0, 98)]),
        *CHALK, roughness=0.9,
    )
    tee_branch = s3d.material(
        s3d.sweep("tee_branch", s3d.polygon(8, 196), [(0, 0, 98), (0, 0, 1000)]),
        *CHALK, roughness=0.9,
    )

    tee_flange_l = s3d.material(
        s3d.sweep("tee_flange_l", s3d.polygon(8, 200), [(-500, 0, 100), (-420, 0, 100)]),
        *SLATE,
    )
    tee_flange_r = s3d.material(
        s3d.sweep("tee_flange_r", s3d.polygon(8, 200), [(420, 0, 100), (500, 0, 100)]),
        *SLATE,
    )
    tee_flange_top = s3d.material(
        s3d.sweep("tee_flange_top", s3d.polygon(8, 200), [(0, 0, 920), (0, 0, 1000)]),
        *SLATE,
    )

    tee_band = s3d.material(
        s3d.sweep("tee_band", s3d.polygon(8, 200), [(0, 0, 620), (0, 0, 680)]),
        *ORANGE,
    )

    return s3d.assembly("ss_pipe_tee", tee_run, tee_branch, tee_flange_l, tee_flange_r, tee_flange_top, tee_band)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_pipe_tee_1x1.glb")
