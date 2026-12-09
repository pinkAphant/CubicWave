"""Ranger Leather Armor Rack 620x480x1680 mm seated at z=0: pine T-frame holding studded leather brigandine vest, forest cloak, and quiver."""
import sand3d as s3d

PINE = ("pine", "#9A7044")
LEATHER = ("leather", "#5A3824")
CLOTH = ("fabric", "#2E5E38")
STEEL = ("brushed_steel", "#AEB6BE")


def build():
    parts = []
    # Pine T-frame: base, upright, crossbar
    parts.append(s3d.material(s3d.box("rack_base", 620, 480, 60), *PINE))
    parts.append(s3d.at(s3d.material(s3d.box("rack_upright", 120, 120, 1620), *PINE), z=60))
    parts.append(s3d.at(s3d.material(s3d.box("rack_crossbar", 620, 90, 90), *PINE), z=1590))
    # Studded leather brigandine vest on the crossbar
    vest = s3d.at(s3d.material(s3d.box("leather_vest", 420, 120, 560), *LEATHER), z=900)
    parts.append(vest)
    for i, sx in enumerate((-1, 1)):
        parts.append(s3d.at(s3d.material(s3d.box(f"vest_shoulder_{i}", 110, 130, 200), *LEATHER), x=sx * 240, z=1330))
    for i, (sx, sz) in enumerate(((-120, 1050), (0, 1050), (120, 1050), (-120, 1250), (0, 1250), (120, 1250))):
        parts.append(s3d.at(s3d.material(s3d.box(f"vest_stud_{i}", 30, 20, 30), *STEEL), x=sx, y=-66, z=sz))
    # Forest cloak draped over the crossbar
    parts.append(s3d.at(s3d.material(s3d.box("forest_cloak", 480, 40, 900), *CLOTH), y=70, z=690))
    # Quiver with arrow shafts on the upright
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("quiver", 130, 420), *LEATHER), x=180, y=0, z=700))
    for i, dx in enumerate((-30, 0, 30)):
        parts.append(s3d.at(s3d.material(s3d.box(f"arrow_shaft_{i}", 14, 14, 260), *PINE), x=180 + dx, z=1100))
    return s3d.assembly("armor_stand_archer_leather", *parts)
