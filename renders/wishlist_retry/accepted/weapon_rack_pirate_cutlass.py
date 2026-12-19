"""Pirate Cutlass & Flintlock Rack 920x400x1220 mm seated at z=0: driftwood oak stand with brass hooks holding four curved cutlasses and two flintlock pistols."""
import sand3d as s3d

OAK = ("oak", "#7A5C40")
BRASS = ("brass", "#D8A84E")
STEEL = ("brushed_steel", "#B8C2CC")
WALNUT = ("walnut", "#5A3820")


def _cutlass(name, x, z):
    hilt = s3d.at(s3d.material(s3d.box(name + "_hilt", 32, 32, 110), *BRASS), x=x, z=z)
    guard = s3d.at(s3d.material(s3d.box(name + "_guard", 110, 20, 16), *BRASS), x=x, y=-10, z=z + 110)
    blade = s3d.at(s3d.material(s3d.wedge(name + "_blade", 44, 14, 620, top=10), *STEEL), x=x, z=z + 126)
    return s3d.group(name, hilt, guard, blade)


def _pistol(name, x, z):
    stock = s3d.at(s3d.material(s3d.box(name + "_stock", 34, 26, 150), *WALNUT), x=x, z=z)
    barrel = s3d.at(s3d.material(s3d.box(name + "_barrel", 26, 26, 190), *STEEL), x=x, y=14, z=z + 150)
    lock = s3d.at(s3d.material(s3d.box(name + "_lockplate", 14, 40, 60), *BRASS), x=x + 20, z=z + 100)
    return s3d.group(name, stock, barrel, lock)


def build():
    parts = []
    # Driftwood stand: two uprights joined by cross rails
    for sx in (-420, 420):
        parts.append(s3d.at(s3d.material(s3d.box(f"upright_{sx}", 60, 60, 1220), *OAK), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("rail_top", 920, 40, 60), *OAK), z=1100))
    parts.append(s3d.at(s3d.material(s3d.box("rail_mid", 920, 40, 60), *OAK), z=620))
    parts.append(s3d.at(s3d.material(s3d.box("rail_low", 920, 40, 60), *OAK), z=140))
    # Brass hooks on the mid rail
    for hx in (-300, -100, 100, 300):
        parts.append(s3d.at(s3d.material(s3d.box(f"hook_{hx}", 20, 60, 20), *BRASS), x=hx, y=-40, z=640))
    # Four curved cutlasses hanging from the hooks
    for i, cx in enumerate((-300, -100, 100, 300)):
        parts.append(_cutlass(f"cutlass_{i}", cx, 200))
    # Two flintlock pistols resting on the low rail
    parts.append(_pistol("pistol_0", -200, 200))
    parts.append(_pistol("pistol_1", 200, 200))
    return s3d.assembly("weapon_rack_pirate_cutlass", *parts)
