"""Single-bowl brushed-steel prep sink with coil-neck pull-down faucet 560x500x400mm."""
import sand3d as s3d

W, D = 560, 500
STEEL = ("brushed_steel", "#B8C0C6")
DARK = ("steel", "#2D3136")
CHROME = ("chrome", "#D0D7DE")


def _b(name, w, d, h, mat, x=0, y=0, z=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat), x=x, y=y, z=z)


def build():
    p = []
    flange = _b("deck_flange", W, D, 16, STEEL, z=164)
    s3d.chamfer(flange, 4, edges="all")
    flange = s3d.cut(flange, _b("bowl_cut", 440, 340, 24, STEEL, z=158))
    p.append(flange)
    basin = s3d.at(s3d.box("wash_bowl", 480, 380, 170), z=5)
    basin = s3d.shell(basin, 12, open="+Z")
    p.append(s3d.material(basin, STEEL[0], STEEL[1]))
    with s3d.facets(12):
        drain = s3d.cylinder("basket_drain", 80, 20)
        p.append(s3d.at(s3d.material(drain, *CHROME), z=8))
        ring = s3d.cylinder("drain_flange_ring", 110, 8)
        p.append(s3d.at(s3d.material(ring, *CHROME), z=16))
    # tall spring-coil spray faucet rising to z=400
    with s3d.facets(8):
        p.append(s3d.at(s3d.material(
            s3d.cylinder("faucet_base", 44, 18), *DARK), y=180, z=180))
        p.append(s3d.at(s3d.material(
            s3d.cylinder("faucet_core", 30, 180), *DARK), y=180, z=190))
    import math as _m
    with s3d.facets(4):
        pts = [(round(28 * _m.cos(_m.radians(120 * t)), 1),
                round(180 + 28 * _m.sin(_m.radians(120 * t)), 1),
                200 + 7 * t) for t in range(23)]
        coil = s3d.wire("spring_coil", pts, 22)
        p.append(s3d.material(coil, *DARK))
    with s3d.facets(8):
        head = s3d.cone("spray_head", 40, 40, d2=20)
        p.append(s3d.at(s3d.material(head, *DARK), y=180, z=365))
    return s3d.assembly("kitchen_sink_single_prep_faucet", *p)
