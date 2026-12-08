"""Pirate Cutlass & Flintlock Rack 920x400x1220 mm seated at z=0: driftwood oak stand with brass hooks holding four curved cutlasses and two flintlock pistols."""
import sand3d as s3d

OAK = ("oak", "#7A5C40")
BRASS = ("brass", "#D8A84E")
STEEL = ("brushed_steel", "#B8C0C8")
WALNUT = ("walnut", "#5A3820")


def _cutlass(name, x, z):
    guard = s3d.at(s3d.material(s3d.box(f"{name}_guard", 140, 24, 24), *BRASS), x=x, y=-100, z=z)
    grip = s3d.at(s3d.material(s3d.box(f"{name}_grip", 34, 34, 150), *WALNUT), x=x, y=-100, z=z + 24)
    blade = s3d.at(s3d.material(s3d.box(f"{name}_blade", 44, 12, 620), *STEEL), x=x, y=-100, z=z + 174)
    return [guard, grip, blade]


def _pistol(name, x, z):
    stock = s3d.at(s3d.material(s3d.box(f"{name}_stock", 40, 40, 220), *WALNUT), x=x, y=-100, z=z)
    barrel = s3d.at(s3d.material(s3d.box(f"{name}_barrel", 30, 30, 200), *STEEL), x=x, y=-100, z=z + 220)
    return [stock, barrel]


def build():
    parts = []
    for sx in (-420, 420):
        parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}", 60, 60, 1220), *OAK), x=sx, y=0, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("base_bar", 920, 80, 60), *OAK), y=0, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("top_bar", 920, 80, 60), *OAK), y=0, z=1160))
    parts.append(s3d.at(s3d.material(s3d.box("mid_bar", 840, 60, 50), *OAK), y=0, z=600))
    for i, x in enumerate((-300, -100, 100, 300)):
        parts += _cutlass(f"cutlass_{i}", x, 650)
    parts += _pistol("pistol_0", -200, 900)
    parts += _pistol("pistol_1", 200, 900)
    return s3d.assembly("weapon_rack_pirate_cutlass", *parts)
