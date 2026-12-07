"""High stilted gravity-fed water barrel with ladder and spigot valve 1220x1220x2440 mm."""
import sand3d as s3d

WOOD = ("pine", "#A0784C")
TANK = ("painted_metal", "#3C647E")
IRON = ("steel", "#3E444A")
TAP = ("brass", "#C49A40")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("leg_-420_-420", 90, 90, 1180), *WOOD), x=-420, y=-420, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("leg_-420_420", 90, 90, 1180), *WOOD), x=-420, y=420, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("leg_420_-420", 90, 90, 1180), *WOOD), x=420, y=-420, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("leg_420_420", 90, 90, 1180), *WOOD), x=420, y=420, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("deck", 1040, 1040, 70), *WOOD), z=1180))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cistern", 920, 1040), *TANK), z=1250))
    parts.append(s3d.at(s3d.material(s3d.box("spigot", 70, 160, 70), *TAP), y=-520, z=1360))
    return s3d.assembly("water_stilted_barrel", *parts)
