"""Tinkerer Brass Goggle Cap 250x270x260 mm seated at z=0."""
import sand3d as s3d

LEATHER = ("leather", "#5A3824")
BRASS = ("brass", "#D8A84E")
GLASS = ("glass", "#68E0FF")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cap_brim", 250, 16), *LEATHER), z=0))
        parts.append(s3d.at(s3d.material(s3d.dome("cap_crown", 224, 150), *LEATHER), z=16))
        parts.append(s3d.at(s3d.material(s3d.torus("goggle_strap", 224, 18), *LEATHER), z=105))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lens_barrel_-1", 84, 46), *BRASS), x=-52, y=-102, z=105, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lens_glass_-1", 64, 10), *GLASS), x=-52, y=-142, z=105, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lens_barrel_1", 84, 46), *BRASS), x=52, y=-102, z=105, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lens_glass_1", 64, 10), *GLASS), x=52, y=-142, z=105, rx=90))
    return s3d.assembly("rpg_helm_clockwork_goggle", *parts)
