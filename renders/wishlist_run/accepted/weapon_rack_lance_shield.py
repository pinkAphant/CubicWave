"""Tournament Lance & Shield Trophy 840x480x2100 mm seated at z=0: oak plinth, twin crossed jousting lances, heraldic heater shield."""
import sand3d as s3d

OAK = ("oak", "#704A2C")
BLUE = ("painted_metal", "#224488")
STEEL = ("brushed_steel", "#AEB6BE")
GOLD = ("brass", "#C99B3B")


def build():
    parts = []
    # Oak plinth seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("plinth_base", 840, 480, 120), *OAK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("plinth_step", 620, 340, 80), *OAK), z=120))

    # Heraldic heater shield standing upright on plinth
    parts.append(s3d.at(s3d.material(s3d.box("shield_face", 480, 36, 620), *BLUE), y=-120, z=200))
    parts.append(s3d.at(s3d.material(s3d.wedge("shield_point", 480, 36, 220), *BLUE), y=-120, z=200, rz=180))
    parts.append(s3d.at(s3d.material(s3d.box("shield_cross_v", 70, 20, 560), *GOLD), y=-146, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("shield_cross_h", 420, 20, 70), *GOLD), y=-146, z=520))

    # Twin crossed jousting lances rising behind shield to z=2100
    with s3d.facets(8):
        for i, sx in enumerate((-1, 1)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"lance_shaft_{i}", 44, 1780), *OAK), x=sx * 120, y=60, z=200, ry=sx * 12))
            parts.append(s3d.at(s3d.material(s3d.cone(f"lance_tip_{i}", 44, 160, d2=10), *STEEL), x=sx * 300, y=60, z=1940, ry=sx * 12))
            parts.append(s3d.at(s3d.material(s3d.box(f"lance_guard_{i}", 120, 120, 20), *GOLD), x=sx * 180, y=60, z=1680, ry=sx * 12))

    return s3d.assembly("weapon_rack_lance_shield", *parts)
