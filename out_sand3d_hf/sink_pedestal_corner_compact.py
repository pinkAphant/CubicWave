"""Compact corner ceramic pedestal sink 480x480x850mm, walls at +X/+Y."""
import sand3d as s3d

CERAMIC = ("ceramic", "#F4F5F6")
STEEL = ("brushed_steel", "#A8B0B7")


def build():
    with s3d.facets(10):
        sec1 = s3d.at(s3d.polygon(8, 176), x=90, y=90, z=0)
        sec2 = s3d.at(s3d.polygon(8, 148), x=90, y=90, z=670)
        leg = s3d.loft("corner_pedestal_leg", sec1, sec2)
        s3d.material(leg, *CERAMIC)

    pts = [(-240, 240), (240, 240), (240, -240),
           (184, -176), (64, -56), (4, 4), (-116, 124), (-176, 184)]
    basin = s3d.extrude("triangular_basin", s3d.poly(pts), 130)
    with s3d.facets(12):
        bowl = s3d.at(s3d.extrude("bowl_tool", s3d.ellipse(250, 250), 97), x=95, y=95, z=36)
    basin = s3d.cut(basin, bowl)
    s3d.material(basin, *CERAMIC)
    s3d.at(basin, z=670)

    with s3d.facets(10):
        drain = s3d.at(s3d.material(s3d.cylinder("basin_drain", 60, 12), *STEEL), x=60, y=60, z=704)
        overflow = s3d.at(s3d.material(s3d.cylinder("overflow_hole", 24, 34), *STEEL),
                          x=25, y=95, z=706)
        faucet = s3d.at(s3d.material(s3d.cylinder("faucet_stem", 32, 44), *STEEL), x=200, y=200, z=800)
    with s3d.facets(8):
        spout = s3d.wire("faucet_spout", [(200, 200, 836), (130, 130, 818)], 26)
    s3d.material(spout, *STEEL)
    lever = s3d.at(s3d.material(s3d.box("faucet_lever", 70, 18, 16), *STEEL),
                   x=205, y=200, z=834)

    return s3d.assembly("sink_pedestal_corner_compact", leg, basin, drain, overflow, faucet, spout, lever)
