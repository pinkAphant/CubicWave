"""Mechanics red rolling steel tool chest with seven drawers and casters 1160x580x1460 mm."""
import sand3d as s3d

BODY = ("painted_metal", "#A83228")
STEEL = ("steel", "#363B40")
HANDLE = ("chrome", "#C0C8D0")
WHEEL = ("rubber", "#242629")


def build():
    parts = []
    with s3d.facets(10):
        for sx in (-490, 490):
            for sy in (-200, 200):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"caster_{sx}_{sy}", 110, 48), *WHEEL), x=sx, y=sy, z=55, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("chest_body", 1160, 580, 1350), *BODY), z=110))
    for dz in range(180, 1340, 185):
        parts.append(s3d.at(s3d.material(s3d.box(f"drawer_{dz}", 1080, 28, 150), *BODY), y=-300, z=dz))
        parts.append(s3d.at(s3d.material(s3d.box(f"pull_{dz}", 980, 26, 26), *HANDLE), y=-318, z=dz + 90))
    return s3d.assembly("locker_rolling_toolchest", *parts)
