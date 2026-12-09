"""station_island_pipe_bollard_pair — 920x220x1020 mm pair of yellow steel pump-guard bollards.

Two concrete-filled steel pipes (painted_metal #e4b424, s3d.facets(12)) with domed tops and
painted_metal #222428 hazard bands, seated at z=0.
"""
import sand3d as s3d

YELLOW = ("painted_metal", "#e4b424")
DARK = ("painted_metal", "#222428")

PIPE_D = 220
PIPE_H = 960
BAND_H = 120


def build():
    parts = []
    for i, xc in enumerate((-350, 350)):
        with s3d.facets(12):
            pipe = s3d.at(s3d.material(s3d.cylinder(f"guard_pipe_{i}", PIPE_D, PIPE_H), *YELLOW), x=xc, z=0)
            band = s3d.at(s3d.material(s3d.cylinder(f"hazard_band_{i}", PIPE_D + 8, BAND_H), *DARK), x=xc, z=PIPE_H - 260)
            dome = s3d.at(s3d.material(s3d.dome(f"pipe_dome_{i}", PIPE_D, 60), *YELLOW), x=xc, z=PIPE_H)
        parts += [pipe, band, dome]
    return s3d.assembly("station_island_pipe_bollard_pair", *parts)
