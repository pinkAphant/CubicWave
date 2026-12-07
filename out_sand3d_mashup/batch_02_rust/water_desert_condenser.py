"""Desert fog-catcher mesh sail frame over covered drip basin 1640x960x2260 mm."""
import sand3d as s3d

FRAME = ("steel", "#484E54")
MESH = ("fabric", "#C6BEAC")
BASIN = ("concrete", "#82807A")
WATER = ("water", "#4CAED8")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("drip_basin", 1640, 960, 320), *BASIN), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("basin_water", 1500, 820, 40), *WATER), z=290))
    parts.append(s3d.at(s3d.material(s3d.box("mast_l", 70, 70, 1940), *FRAME), x=-740, z=320))
    parts.append(s3d.at(s3d.material(s3d.box("mast_r", 70, 70, 1940), *FRAME), x=740, z=320))
    parts.append(s3d.at(s3d.material(s3d.box("top_bar", 1560, 60, 60), *FRAME), z=2200))
    parts.append(s3d.at(s3d.material(s3d.box("fog_mesh_sail", 1420, 24, 1700), *MESH), z=480))
    return s3d.assembly("water_desert_condenser", *parts)
