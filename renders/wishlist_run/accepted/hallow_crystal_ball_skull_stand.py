"""Mystic plasma crystal ball on 3-skull pedestal (165x165x240mm)."""
import sand3d as s3d

BONE = ("ceramic", "#D6D3D1")
GLASS = ("glass", "#E0F2FE")
NEBULA = ("light", "#A855F7")


def build():
    parts = []
    with s3d.facets(8):
        for i, (sx, sy) in enumerate([(-42, -24), (42, -24), (0, 42)]):
            sk = s3d.at(s3d.material(s3d.sphere(f"skull_{i}", 56), *BONE), x=sx, y=sy, z=0)
            parts.append(sk)
        orb = s3d.at(s3d.material(s3d.sphere("crystal_orb", 124), *GLASS), z=116)
        core = s3d.at(s3d.material(s3d.sphere("nebula_core", 64), *NEBULA), z=148)
        parts.extend([orb, core])
    return s3d.assembly("hallow_crystal_ball_skull_stand", *parts)
