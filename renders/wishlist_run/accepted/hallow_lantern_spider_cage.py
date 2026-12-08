"""Rusted iron birdcage lantern with glowing skull seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#3f3f46")
BONE = ("ceramic", "#e5e0d5")
GLOW = ("light", "#4ade80")


def build():
    parts = []
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("cage_base", 180, 16), *STEEL), z=0)
        dome = s3d.at(s3d.material(s3d.dome("cage_dome", 180, 100), *STEEL), z=220)
        parts.extend([base, dome])
        for i in range(8):
            parts.append(s3d.at(s3d.material(s3d.box(f"cage_bar_{i}", 10, 10, 204), *STEEL), x=82, z=16, rz=i * 45))
        skull = s3d.at(s3d.material(s3d.sphere("skull_head", 96), *BONE), z=16)
        jaw = s3d.at(s3d.material(s3d.box("skull_jaw", 64, 56, 32), *BONE), z=16)
        parts.extend([skull, jaw])
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"eye_socket_{sx}", 24, 16, 24), *GLOW), x=sx * 22, y=-42, z=60))
    return s3d.assembly("hallow_lantern_spider_cage", *parts)
