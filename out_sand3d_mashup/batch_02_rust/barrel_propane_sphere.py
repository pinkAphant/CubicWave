"""Pressurized spherical propane storage tank on tripod steel legs 1160x1160x1460 mm."""
import sand3d as s3d

TANK = ("painted_metal", "#C8C6BC")
STEEL = ("steel", "#40464C")
VALVE = ("brass", "#C49C42")


def build():
    parts = []
    for ang in (0, 120, 240):
        parts.append(s3d.at(s3d.material(s3d.box(f"leg_{ang}", 90, 90, 620), *STEEL), y=-380, z=0, rz=ang))
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.sphere("sphere_tank", 1080), *TANK), z=260))
        parts.append(s3d.at(s3d.material(s3d.cylinder("valve_neck", 160, 140), *VALVE), z=1320))
    return s3d.assembly("barrel_propane_sphere", *parts)
