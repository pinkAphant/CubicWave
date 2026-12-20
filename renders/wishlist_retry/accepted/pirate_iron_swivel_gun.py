"""Iron Rail Swivel Gun Post 520x780x1180 mm seated at z=0: oak ship-bulwark post topped with a steel U-yoke cradling a flared-muzzle brass swivel cannon."""
import sand3d as s3d

OAK = ("oak", "#6B462A")
STEEL = ("steel", "#343840")
BRASS = ("brass", "#C49A42")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.at(s3d.box("post_base", 520, 520, 60), z=0), *OAK))
        parts.append(s3d.material(s3d.at(s3d.box("post_column", 220, 220, 780), z=60), *OAK))
        parts.append(s3d.material(s3d.at(s3d.box("yoke_crossbar", 520, 120, 60), z=840), *STEEL))
        parts.append(s3d.material(s3d.at(s3d.box("yoke_arm_l", 60, 120, 140), x=-230, z=900), *STEEL))
        parts.append(s3d.material(s3d.at(s3d.box("yoke_arm_r", 60, 120, 140), x=230, z=900), *STEEL))
        parts.append(s3d.material(s3d.at(s3d.cylinder("swivel_barrel", 110, 560), x=-280, z=1000, ry=90), *BRASS))
        parts.append(s3d.material(s3d.at(s3d.cone("swivel_muzzle", 110, 120, d2=170), x=280, z=1000, ry=90), *BRASS))
        parts.append(s3d.material(s3d.at(s3d.cylinder("swivel_breech", 130, 120), x=-400, z=1000, ry=90), *BRASS))
    return s3d.assembly("pirate_iron_swivel_gun", *parts)
