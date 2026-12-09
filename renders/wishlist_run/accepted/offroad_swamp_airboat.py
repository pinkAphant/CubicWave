"""Flat-bottomed swamp airboat with shrouded rear fan cage, twin rudders, and bow spotlights."""
import sand3d as s3d

ALUM = ("aluminium", "#B8C2C8")
DARK = ("painted_metal", "#2E3438")
STEEL = ("steel", "#383C42")
LIGHT = ("light", "#FFE88A")

HULL_W = 2280
HULL_L = 4860


def build():
    parts = []
    # Flat-bottomed aluminium Jon-boat hull seated at z=0
    hull_outer = s3d.at(s3d.box("jon_hull_outer", HULL_W, HULL_L, 620), z=0)
    hull_cav = s3d.at(s3d.box("jon_hull_cav", HULL_W - 120, HULL_L - 160, 560), z=80)
    hull = s3d.cut(hull_outer, hull_cav)
    parts.append(s3d.material(hull, *ALUM))

    # Raised dark operator bench inside hull
    bench = s3d.at(s3d.box("operator_bench", 1400, 420, 360), y=680, z=80)
    parts.append(s3d.material(bench, *DARK))

    # Rear engine block + shrouded steel fan cage (z = 620..2140)
    engine = s3d.at(s3d.box("rear_engine", 680, 520, 480), y=-2180, z=620)
    parts.append(s3d.material(engine, *STEEL))

    with s3d.facets(12):
        cage_outer = s3d.at(s3d.tube("fan_cage_outer", 1520, 1420, 1480), y=-2120, z=620)
        prop_hub = s3d.at(s3d.cylinder("fan_prop_hub", 260, 220), y=-2120, z=1240)
        parts.extend([s3d.material(cage_outer, *STEEL), s3d.material(prop_hub, *STEEL)])

    # Twin rudders at stern
    for sx in (-420, 420):
        rudder = s3d.at(s3d.box(f"twin_rudder_{sx}", 40, 260, 480), x=sx, y=-2300, z=0)
        parts.append(s3d.material(rudder, *DARK))

    # Bow spotlights
    for sx in (-860, 860):
        spot = s3d.at(s3d.box(f"bow_spotlight_{sx}", 140, 100, 120), x=sx, y=2340, z=420)
        parts.append(s3d.material(spot, *LIGHT))

    return s3d.assembly("offroad_swamp_airboat", *parts)
