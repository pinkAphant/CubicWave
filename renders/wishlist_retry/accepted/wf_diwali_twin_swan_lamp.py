"""Twin-swan brass Diwali oil lamp with scalloped central cup at z=0."""
import sand3d as s3d

BRASS = ("brass", "#D6A84A")
FLAME = ("light", "#FFAA2B")


def build():
    parts = []
    # Twin swan bodies flanking central cup
    with s3d.facets(8):
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"swan_body_{sx}", 104), *BRASS), x=sx * 88, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"swan_neck_{sx}", 32, 150), *BRASS), x=sx * 88, z=80))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"swan_head_{sx}", 42), *BRASS), x=sx * 88, z=218))
            parts.append(s3d.at(s3d.material(s3d.cone(f"swan_flame_{sx}", 24, 42), *FLAME), x=sx * 88, z=250))
        # Central scalloped oil cup
        parts.append(s3d.at(s3d.material(s3d.cylinder("central_cup", 96, 72), *BRASS), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("central_flame", 48, 110), *FLAME), z=72))
    return s3d.assembly("wf_diwali_twin_swan_lamp", *parts)
