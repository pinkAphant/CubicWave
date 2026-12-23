"""Steel bar stool with round leather seat at z=0 (450x450x900 mm)."""
import sand3d as s3d

STEEL = ("steel", "#8A8F98")
LEATHER = ("leather", "#6B3E26")


def build():
    parts = []
    with s3d.facets(8):
        for i, (x, y) in enumerate(((-180, -180), (180, -180), (-180, 180), (180, 180))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"leg_{i}", 24, 620), *STEEL), x=x, y=y, z=0))
        parts.append(s3d.at(s3d.material(s3d.torus("foot_ring", 340, 20), *STEEL), z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("seat_pad", 450, 60), *LEATHER), z=620))
        parts.append(s3d.at(s3d.material(s3d.cylinder("backrest_post", 24, 280), *STEEL), x=0, y=180, z=680))
        parts.append(s3d.at(s3d.material(s3d.cylinder("backrest_pad", 220, 40), *LEATHER), x=0, y=180, z=860))
    return s3d.assembly("app_3dc45474", *parts)
