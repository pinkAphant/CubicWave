"""Vertical fractionating column oil refinery with helical condenser coil 1320x1320x2860 mm."""
import sand3d as s3d

TOWER = ("steel", "#4A5058")
BASE = ("concrete", "#76797C")
COIL = ("copper", "#BC7744")
FIRE = ("light", "#FF5818")
GAUGE = ("brass", "#C9A144")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("footing_pad", 1320, 1320, 180), *BASE), z=0))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("lower_boiler", 920, 760), *TOWER), z=180))
        parts.append(s3d.at(s3d.material(s3d.cylinder("column_mid", 640, 1180), *TOWER), z=940))
        parts.append(s3d.at(s3d.material(s3d.tube("exhaust_top", 280, 220, 740), *TOWER), z=2120))
        for cz in range(1060, 1980, 220):
            parts.append(s3d.at(s3d.material(s3d.torus(f"coil_{cz}", 740, 44), *COIL), z=cz))
    parts.append(s3d.at(s3d.material(s3d.box("firebox_slot", 360, 120, 220), *FIRE), y=-450, z=260))
    parts.append(s3d.at(s3d.material(s3d.box("gauge_box", 180, 120, 220), *GAUGE), x=480, y=-220, z=760))
    return s3d.assembly("refinery_vertical_tower", *parts)
