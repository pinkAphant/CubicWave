"""Classic fluted white ceramic pedestal sink 600x480x860mm."""
import sand3d as s3d

CERAMIC = ("ceramic", "#F4F5F6")
CHROME = ("chrome", "#D0D7DE")


def build():
    with s3d.facets(10):
        foot = s3d.at(s3d.material(
            s3d.extrude("octagonal_foot", s3d.polygon(8, 300), 70), *CERAMIC), z=0)
        sec1 = s3d.at(s3d.polygon(10, 170), z=70)
        sec2 = s3d.at(s3d.polygon(10, 140), z=660)
        column = s3d.loft("fluted_column", sec1, sec2)
        s3d.material(column, *CERAMIC)

    deck = s3d.box("basin_deck", 600, 480, 140)
    with s3d.facets(16):
        bowl = s3d.at(s3d.extrude("bowl_tool", s3d.ellipse(440, 300), 117), z=23)
    deck = s3d.cut(deck, bowl)
    s3d.material(deck, *CERAMIC)
    s3d.at(deck, z=660)

    with s3d.facets(12):
        drain = s3d.at(s3d.material(s3d.cylinder("drain_ring", 70, 37), *CHROME), z=658)
        stem = s3d.at(s3d.material(s3d.cylinder("spout_stem", 34, 45), *CHROME), y=205, z=800)
    with s3d.facets(10):
        spout = s3d.wire("arched_spout", [(0, 205, 845), (0, 150, 845), (0, 105, 812)], 30)
    s3d.material(spout, *CHROME)
    knobs = []
    with s3d.facets(12):
        for sx in (-95, 95):
            knobs.append(s3d.at(s3d.material(
                s3d.cylinder(f"knob_{sx}", 46, 30), *CHROME), x=sx, y=205, z=800))

    return s3d.assembly("sink_pedestal_classic_ceramic", foot, column, deck, drain, stem, spout, *knobs)
