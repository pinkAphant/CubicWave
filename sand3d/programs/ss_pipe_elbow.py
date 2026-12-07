"""ss_pipe_elbow — 1000 x 1000 x 200 90-degree coolant bend in the X-Z plane.

Two octagon OD 196 chalk arms on grid axes: the X-arm axis z=+98 spans
x in [-500, 402] (z in [0, 196]), the Z-arm axis x=+402 spans z in [98, 1000]
(x in [304, 500]); the arms overlap at the corner. Slate OD 200 x 80 flanges
close both ends (axis z=+100 / x=+400, each section fitting its 100 mm leg
exactly). An orange OD 200 x 60 band rides the Z-arm at z in [620, 680] on
axis x=+400 — the flange axis, not the arm axis, so the d=200 section stays
inside x <= 500. Envelope lands exactly x in [-500, 500], z in [0, 1000],
y in [-100, 100], floor-seated.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
SLATE = ("painted_metal", "#23282D")
ORANGE = ("painted_metal", "#D85A2A")


def build():
    elbow_arm_x = s3d.material(
        s3d.sweep("elbow_arm_x", s3d.polygon(8, 196), [(-500, 0, 98), (402, 0, 98)]),
        *CHALK, roughness=0.9,
    )
    elbow_arm_z = s3d.material(
        s3d.sweep("elbow_arm_z", s3d.polygon(8, 196), [(402, 0, 98), (402, 0, 1000)]),
        *CHALK, roughness=0.9,
    )

    elbow_flange_x = s3d.material(
        s3d.sweep("elbow_flange_x", s3d.polygon(8, 200), [(-500, 0, 100), (-420, 0, 100)]),
        *SLATE,
    )
    elbow_flange_z = s3d.material(
        s3d.sweep("elbow_flange_z", s3d.polygon(8, 200), [(400, 0, 920), (400, 0, 1000)]),
        *SLATE,
    )

    elbow_band = s3d.material(
        s3d.sweep("elbow_band", s3d.polygon(8, 200), [(400, 0, 620), (400, 0, 680)]),
        *ORANGE,
    )

    return s3d.assembly("ss_pipe_elbow", elbow_arm_x, elbow_arm_z, elbow_flange_x, elbow_flange_z, elbow_band)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_pipe_elbow_1x1.glb")
