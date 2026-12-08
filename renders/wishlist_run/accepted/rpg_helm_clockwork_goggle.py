"""Tinkerer Brass Goggle Cap 250x270x260 mm seated at z=0: stitched leather aviator cap fitted with twin geared telescoping glass lenses."""
import sand3d as s3d

LEATHER = ("leather", "#5A3824")
BRASS = ("brass", "#D8A84E")
GLASS = ("glass", "#68E0FF")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cap_crown", 220, 150), *LEATHER), z=0))
        parts.append(s3d.at(s3d.material(s3d.dome("cap_dome", 220, 110), *LEATHER), z=150))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cap_brim", 250, 16), *LEATHER), z=0))
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"lens_ring_{sx}", 86, 26), *BRASS), x=sx * 56, y=-104, z=110, rx=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"lens_glass_{sx}", 64, 12), *GLASS), x=sx * 56, y=-122, z=110, rx=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"gear_cog_{sx}", 44, 18), *BRASS), x=sx * 108, y=-40, z=110, ry=90))
    return s3d.assembly("rpg_helm_clockwork_goggle", *parts)
