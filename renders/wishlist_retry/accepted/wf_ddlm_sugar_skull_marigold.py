"""Ornate sugar skull calavera with marigold crown seated at z=0."""
import sand3d as s3d

CERAMIC = ("ceramic", "#F4EFE6")
MAGENTA = ("painted_metal", "#E0287A")
ORANGE = ("painted_metal", "#F26B1D")
GOLD = ("painted_metal", "#E8B820")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("skull_jaw", 120, 48), *CERAMIC), z=0))
        parts.append(s3d.at(s3d.material(s3d.sphere("skull_cranium", 220), *CERAMIC), z=48))
        for sx in (-42, 42):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"eye_socket_{sx}", 52), *MAGENTA), x=sx, y=-88, z=150))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"cheek_floral_{sx}", 36), *ORANGE), x=sx, y=-84, z=108))
        parts.append(s3d.at(s3d.material(s3d.cone("nose_bridge", 28, 34, d2=12), *MAGENTA), y=-102, z=126))
        parts.append(s3d.at(s3d.material(s3d.box("forehead_cross_v", 18, 14, 56), *MAGENTA), y=-96, z=188))
        parts.append(s3d.at(s3d.material(s3d.box("forehead_cross_h", 48, 14, 18), *MAGENTA), y=-96, z=210))
    with s3d.facets(6):
        for i in range(6):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"marigold_{i}", 48), *ORANGE), x=-75 + i * 30, y=0, z=232))
    return s3d.assembly("wf_ddlm_sugar_skull_marigold", *parts)
