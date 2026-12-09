"""Rust C12 arctic skin armored door seated at z=0: frost white and ice blue heavy armored door with riveted frame, viewing slit, and locking wheel."""
import sand3d as s3d

WHITE = ("painted_metal", "#DCE4EC")
BLUE = ("painted_metal", "#5FA8D3")
STEEL = ("steel", "#343A40")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("threshold", 120, 950, 40), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("jamb_l", 120, 90, 2010), *WHITE), y=-430, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("jamb_r", 120, 90, 2010), *WHITE), y=430, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("lintel", 120, 950, 90), *WHITE), z=1960))
    parts.append(s3d.at(s3d.material(s3d.box("door_leaf", 60, 770, 1920), *WHITE), z=40))
    parts.append(s3d.at(s3d.material(s3d.box("armor_band", 76, 770, 220), *BLUE), z=900))
    parts.append(s3d.at(s3d.material(s3d.box("view_slit", 76, 300, 60), *STEEL), z=1500))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("lock_wheel", 220, 60), *BLUE), x=60, y=200, z=1000, ry=90))
    return s3d.assembly("c12_arctic_armored_door", *parts)
