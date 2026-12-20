"""Blue expedition waterproof HDPE dry barrel with galvanized lever-lock rim."""
import sand3d as s3d

PLASTIC = ("plastic", "#245C96")
STEEL = ("steel", "#8C9298")


def build():
    parts = []
    with s3d.facets(18):
        parts.append(s3d.at(s3d.material(s3d.cylinder("barrel_foot", 360, 24), *PLASTIC), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("barrel_lower", 360, 280, d2=410), *PLASTIC), z=24))
        parts.append(s3d.at(s3d.material(s3d.cone("barrel_upper", 410, 280, d2=360), *PLASTIC), z=304))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lever_lock_rim", 410, 28), *STEEL), z=584))
        parts.append(s3d.at(s3d.material(s3d.cylinder("barrel_lid", 360, 28), *PLASTIC), z=612))
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"grab_handle_{sx}", 24, 120, 24), *STEEL), x=sx * 198, z=440))
    return s3d.assembly("wasteland_waterproof_dry_barrel", *parts)
