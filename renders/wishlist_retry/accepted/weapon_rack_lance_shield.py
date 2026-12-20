"""Tournament Lance & Shield Trophy 840x480x2100 mm seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#704A2C")
BLUE = ("painted_metal", "#224488")
GOLD = ("brass", "#D8A84E")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    parts = []
    # Oak plinth seated at z=0
    plinth = s3d.at(s3d.material(s3d.box("oak_plinth", 840, 480, 120), *OAK), z=0)
    parts.append(plinth)

    # Twin crossed jousting lances behind shield
    with s3d.facets(10):
        for i, sx in enumerate((-1, 1)):
            shaft = s3d.at(
                s3d.material(s3d.cylinder(f"lance_shaft_{i}", 44, 1820), *OAK),
                x=sx * 120,
                y=120,
                z=120,
                ry=sx * 14,
            )
            tip = s3d.at(
                s3d.material(s3d.cone(f"lance_tip_{i}", 44, 160, d2=12), *STEEL),
                x=sx * 560,
                y=120,
                z=1860,
                ry=sx * 14,
            )
            parts.extend([shaft, tip])

    # Heraldic heater shield on front of plinth
    shield = s3d.at(
        s3d.material(s3d.box("heater_shield", 460, 36, 620), *BLUE),
        x=0,
        y=-120,
        z=120,
    )
    cross_v = s3d.at(s3d.material(s3d.box("shield_cross_v", 70, 16, 420), *GOLD), x=0, y=-142, z=220)
    cross_h = s3d.at(s3d.material(s3d.box("shield_cross_h", 320, 16, 70), *GOLD), x=0, y=-142, z=440)
    parts.extend([shield, cross_v, cross_h])

    return s3d.assembly("weapon_rack_lance_shield", *parts)
