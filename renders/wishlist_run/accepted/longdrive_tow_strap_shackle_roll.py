"""Rolled nylon recovery tow strap with shackle seated at z=0."""
import sand3d as s3d

FABRIC = ("fabric", "#E4B424")
SHACKLE = ("painted_metal", "#C82824")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("strap_coil", 190, 96), *FABRIC), z=0))
        parts.append(s3d.at(s3d.material(s3d.torus("strap_top_coil", 150, 22), *FABRIC), z=88))
        parts.append(s3d.at(s3d.material(s3d.torus("shackle_bow", 64, 16), *SHACKLE), x=70, z=10, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("shackle_pin", 16, 64), *SHACKLE), x=38, z=42, ry=90))
    return s3d.assembly("longdrive_tow_strap_shackle_roll", *parts)
