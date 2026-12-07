"""ss_pipe_straight — 3000 x 200 x 200 octagonal conduit run along X, floor-seated.

Core pipe: octagon OD 196 chalk, axis z=+100 (y/z +/-98 about it). Slate OD 200 x 80
end flanges at x in [-1500,-1420] and [1420,1500]; orange OD 200 x 60 bands centered
on x=+/-600. The OD 200 hardware defines the exact 200 mm envelope; the OD 196
core runs 2 mm inside it everywhere. Authored z in [0, 200], y in [-100, 100].
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
SLATE = ("painted_metal", "#23282D")
ORANGE = ("painted_metal", "#D85A2A")


def build():
    pipe_body = s3d.material(
        s3d.sweep("pipe_body", s3d.polygon(8, 196), [(-1500, 0, 100), (1500, 0, 100)]),
        *CHALK, roughness=0.9,
    )

    pipe_flanges = s3d.material(
        s3d.sweep("pipe_flanges", s3d.polygon(8, 200), [(-1500, 0, 100), (-1420, 0, 100)]),
        *SLATE,
    )
    pipe_flanges = s3d.join(
        pipe_flanges,
        s3d.material(
            s3d.sweep("pipe_flange_hi", s3d.polygon(8, 200), [(1420, 0, 100), (1500, 0, 100)]),
            *SLATE,
        ),
    )

    pipe_bands = s3d.material(
        s3d.sweep("pipe_bands", s3d.polygon(8, 200), [(570, 0, 100), (630, 0, 100)]),
        *ORANGE,
    )
    pipe_bands = s3d.join(
        pipe_bands,
        s3d.material(
            s3d.sweep("pipe_band_lo", s3d.polygon(8, 200), [(-630, 0, 100), (-570, 0, 100)]),
            *ORANGE,
        ),
    )

    return s3d.assembly("ss_pipe_straight", pipe_body, pipe_flanges, pipe_bands)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_pipe_straight_3m.glb")
