"""Shaman Bone Windchime Totem 580x580x1860 mm seated at z=0."""
import sand3d as s3d

BARK = ("bark", "#5A4028")
BONE = ("plastic", "#DFD8C8")
BRASS = ("brass", "#C89844")


def build():
    parts = []
    with s3d.facets(6):
        parts.append(s3d.at(s3d.material(s3d.cylinder("base", 320, 60), *BARK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pole", 90, 1800), *BARK), z=60))
        parts.append(s3d.at(s3d.material(s3d.box("arm", 520, 50, 50), *BARK), x=220, z=1760))
        for i, bx in enumerate((120, 240, 360, 480)):
            z0 = 1200 + (i % 2) * 120
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"bone_{i}", 36, 1860 - z0), *BONE), x=bx, z=z0))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"bell_{i}", 70), *BRASS), x=bx, z=z0 - 70))
    return s3d.assembly("totem_bone_windchime", *parts)
