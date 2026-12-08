"""Wheeled pneumatic rebar-bolt launcher rig seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#3C4044")
ORANGE = ("painted_metal", "#C65A24")
BRUSHED = ("brushed_steel", "#969CA2")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    with s3d.facets(14):
        for sx in (-1, 1):
            wheel = s3d.at(s3d.cylinder(f"cart_wheel_{sx}", 220, 48), x=sx * 246, y=220, z=110, ry=90)
            parts.append(s3d.material(wheel, *RUBBER))
        axle = s3d.at(s3d.cylinder("cart_axle", 36, 540), x=-270, y=220, z=110, ry=90)
        parts.append(s3d.material(axle, *STEEL))

    chassis = s3d.at(s3d.box("cart_chassis", 440, 560, 44), z=110)
    parts.append(s3d.material(chassis, *STEEL))

    with s3d.facets(14):
        tank = s3d.at(s3d.cylinder("air_tank", 240, 520), x=0, y=120, z=420, rx=90)
        parts.append(s3d.material(tank, *ORANGE))
        breech = s3d.at(s3d.cylinder("breech_barrel", 96, 420), x=0, y=-140, z=420, rx=90)
        parts.append(s3d.material(breech, *BRUSHED))
        muzzle = s3d.at(s3d.tube("muzzle_collar", 116, 76, 60), x=0, y=-540, z=420, rx=90)
        parts.append(s3d.material(muzzle, *STEEL))

    cradle = s3d.at(s3d.box("tank_cradle", 280, 320, 260), z=154)
    parts.append(s3d.material(cradle, *STEEL))

    lever = s3d.at(s3d.box("trigger_valve_lever", 24, 140, 24), x=60, y=-180, z=340, rx=25)
    parts.append(s3d.material(lever, *ORANGE))

    return s3d.assembly("scrap_pneumatic_bolt_driver", *parts)
