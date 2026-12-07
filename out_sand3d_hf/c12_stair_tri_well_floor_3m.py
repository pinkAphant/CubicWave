"""Equilateral-triangle stairwell floor with a genuine 240-degree open well."""
import sand3d as s3d

WIDTH, DEPTH, SLAB_H, GUARD_H = 3000, 2598, 200, 1000
OAK = ("oak", "#be8f58")
PINE = ("pine", "#c4955e")
WALNUT = ("walnut", "#5e3c24")


def build():
    parts = []
    sector = [(0, 0), (-866, 500), (0, 1268), (866, 500)]
    parts.append(s3d.material(s3d.extrude("upper_landing_oak_slab", s3d.poly(sector), 200), *OAK))
    parts.append(s3d.material(s3d.at(s3d.box("upper_landing_apex_cap", 40, 31, 200), y=1284, z=0), *OAK))
    parts.append(s3d.material(s3d.at(s3d.box("triangle_base_perimeter_rim", 3000, 100, 200), y=-1249, z=0), *PINE))
    with s3d.facets(8):
        for i, x in enumerate((-1490, 1490)):
            parts.append(s3d.material(s3d.wire(f"open_well_perimeter_edge_{i}", [(x, -1289, 100), (-866 if x < 0 else 866, 500, 100)], 20), *PINE))
        path = [(0, 0, 1177), (-866, 500, 1177), (0, 1268, 1177), (866, 500, 1177), (0, 0, 1177)]
        parts.append(s3d.material(s3d.wire("dropoff_walnut_handrail", path, 45), *WALNUT))
        parts.append(s3d.material(s3d.wire("dropoff_walnut_midrail", [(x, y, 700) for x, y, z in path], 28), *WALNUT))
        for i, (x, y) in enumerate(sector):
            parts.append(s3d.material(s3d.at(s3d.cylinder(f"guard_post_{i}", 45, 977), x=x, y=y, z=200), *WALNUT))
        for i, (x, y) in enumerate(((-433, 250), (433, 250), (0, 650))):
            parts.append(s3d.material(s3d.at(s3d.cylinder(f"guard_baluster_{i}", 24, 977), x=x, y=y, z=200), *WALNUT))
    return s3d.assembly("c12_stair_tri_well_floor_3m", *parts)
