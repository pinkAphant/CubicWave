"""Faceted glass pineapple candy jar with diamond-cut body and spiky crown lid."""
import sand3d as s3d

GLASS = ("glass", "#E8F5EC")
LEAF = ("glass", "#4CAF50")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("jar_foot", 96, 16), *GLASS), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("jar_stem", 48, 24), *GLASS), z=16))
        parts.append(s3d.at(s3d.material(s3d.cylinder("jar_body", 136, 120), *GLASS), z=40))
        parts.append(s3d.at(s3d.material(s3d.cylinder("jar_neck", 104, 24), *GLASS), z=160))
        parts.append(s3d.at(s3d.material(s3d.cylinder("jar_lid", 116, 16), *GLASS), z=184))
    # Diamond-cut relief ribs around the belly
    for i in range(8):
        parts.append(s3d.at(s3d.material(s3d.box(f"relief_rib_{i}", 12, 12, 100), *GLASS), x=0, y=64, z=50, rz=i * 45))
    # Spiky crown-leaf finial lid
    with s3d.facets(4):
        for i in range(6):
            parts.append(s3d.at(s3d.material(s3d.cone(f"crown_leaf_{i}", 24, 48, d2=4), *LEAF), x=0, y=32, z=176, rx=-20, rz=i * 60))
        parts.append(s3d.at(s3d.material(s3d.cone("crown_center", 32, 56, d2=4), *LEAF), z=168))
    return s3d.assembly("candy_dish_pineapple_jar", *parts)
