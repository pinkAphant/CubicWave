"""Double-bowl brushed-steel drop-in kitchen sink with gooseneck faucet 840x540x420mm."""
import sand3d as s3d

W, D = 840, 540
STEEL = ("brushed_steel", "#B8C0C6")
CHROME = ("chrome", "#D0D7DE")


def _b(name, w, d, h, mat, x=0, y=0, z=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat), x=x, y=y, z=z)


def build():
    p = []
    # rolled-lip deck flange, rim top at z=190
    flange = _b("deck_flange", W, D, 16, STEEL, z=174)
    s3d.chamfer(flange, 4, edges="all")
    cuts = [_b(f"bowl_{i}_cut", 328, 378, 24, STEEL, x=x, z=168)
            for i, x in enumerate((-210, 210))]
    flange = s3d.cut(flange, *cuts)
    p.append(flange)
    # deep basins (190 mm drop below the rim datum)
    for i, x in enumerate((-210, 210)):
        basin = s3d.at(s3d.box(f"basin_{i}", 360, 410, 186), x=x, z=0)
        basin = s3d.shell(basin, 12, open="+Z")
        p.append(s3d.material(basin, STEEL[0], STEEL[1]))
        with s3d.facets(12):
            drain = s3d.cylinder(f"drain_{i}", 70, 14)
            p.append(s3d.at(s3d.material(drain, *CHROME), x=x, z=4))
    with s3d.facets(10):
        # high-arc gooseneck faucet at back
        p.append(s3d.at(s3d.material(
            s3d.cylinder("faucet_base", 48, 20), *CHROME), y=190, z=190))
        p.append(s3d.at(s3d.material(
            s3d.cylinder("faucet_riser", 30, 130), *CHROME), y=190, z=210))
        arc = s3d.wire("faucet_gooseneck", [
            (0, 190, 340), (0, 160, 398), (0, 110, 408),
            (0, 60, 396), (0, 45, 356)], 26)
        p.append(s3d.material(arc, *CHROME))
        spout = s3d.cylinder("faucet_spout", 26, 56)
        p.append(s3d.at(s3d.material(spout, *CHROME), y=45, z=310))
        # side single-lever mixer resting on the faucet base
        lever = s3d.cylinder("mixer_lever", 16, 70)
        p.append(s3d.at(s3d.material(lever, *CHROME), x=18, y=190, z=214, rx=20))
        # soap dispenser pump
        pump = s3d.cylinder("soap_dispenser_body", 36, 90)
        p.append(s3d.at(s3d.material(pump, *CHROME), x=-80, y=190, z=190))
        stem = s3d.cylinder("soap_pump_stem", 14, 34)
        p.append(s3d.at(s3d.material(stem, *CHROME), x=-80, y=190, z=280))
        nozzle = s3d.cylinder("soap_nozzle", 12, 44)
        p.append(s3d.at(s3d.material(nozzle, *CHROME), x=-88, y=190, z=300, ry=90))
    return s3d.assembly("kitchen_sink_double_steel_dropin", *p)
