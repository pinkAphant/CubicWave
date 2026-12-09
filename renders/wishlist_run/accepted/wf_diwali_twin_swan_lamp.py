"""Twin-swan brass diya lamp with scalloped central oil cup."""
import sand3d as s3d

BRASS = ("brass", "#D6A84A")
FLAME = ("light", "#FFB830")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("lamp_base", 140, 18), *BRASS), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_stem", 36, 110), *BRASS), z=18))
        parts.append(s3d.at(s3d.material(s3d.cone("center_cup", 44, 48, d2=96), *BRASS), z=128))
        parts.append(s3d.at(s3d.material(s3d.cone("center_flame", 24, 56, d2=0), *FLAME), z=176))
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"swan_neck_{sx}", 24, 140), *BRASS), x=sx * 96, z=18))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"swan_body_{sx}", 68), *BRASS), x=sx * 96, z=158))
            parts.append(s3d.at(s3d.material(s3d.cone(f"swan_flame_{sx}", 18, 42, d2=0), *FLAME), x=sx * 96, z=218))
    return s3d.assembly("wf_diwali_twin_swan_lamp", *parts)
