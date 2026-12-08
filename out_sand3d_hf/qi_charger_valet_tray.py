import sand3d as s3d

LEATHER = ("leather", "#5C3B26")
WALNUT = ("walnut", "#6E472B")
BRASS = ("brass", "#C8A042")


def build():
    base = s3d.at(s3d.material(s3d.box("tray_floor", 240, 160, 12), *WALNUT), z=0)
    parts = [base]
    for side, y in (("front", -75), ("rear", 75)):
        parts.append(s3d.at(s3d.material(s3d.box(f"{side}_raised_wall", 240, 10, 16), *WALNUT), y=y, z=12))
    for side, x in (("left", -115), ("right", 115)):
        parts.append(s3d.at(s3d.material(s3d.box(f"{side}_raised_wall", 10, 140, 16), *WALNUT), x=x, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("well_divider", 10, 140, 16), *WALNUT), x=-10, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("leather_qi_zone", 100, 130, 10), *LEATHER), x=-65, z=12))
    for i, (x, y) in enumerate(((-110, -70), (-110, 70), (110, -70), (110, 70))):
        parts.append(s3d.at(s3d.material(s3d.box(f"brass_corner_trim_{i}", 10, 10, 16), *BRASS), x=x, y=y, z=12))
    return s3d.assembly("qi_charger_valet_tray", *parts)
