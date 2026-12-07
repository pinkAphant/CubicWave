"""Elevated conical water tower cistern on braced steel tripod 1680x1680x2860 mm."""
import sand3d as s3d

STEEL = ("steel", "#42484E")
TANK = ("painted_metal", "#5A6C74")
ROOF = ("painted_metal", "#7C442B")
PIPE = ("brushed_steel", "#707880")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("leg_-420_-420", 90, 90, 1180), *STEEL), x=-420, y=-420, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("leg_-420_420", 90, 90, 1180), *STEEL), x=-420, y=420, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("leg_420_-420", 90, 90, 1180), *STEEL), x=420, y=-420, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("leg_420_420", 90, 90, 1180), *STEEL), x=420, y=420, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("deck", 1040, 1040, 70), *STEEL), z=1180))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cistern", 920, 1040), *TANK), z=1250))
        parts.append(s3d.at(s3d.material(s3d.cone("cap_roof", 1020, 420, d2=60), *ROOF), z=2290))
    return s3d.assembly("water_conical_tower", *parts)
