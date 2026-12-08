"""Bourbon Street hurricane-cocktail neon wall sign (540x80x780mm)."""
import sand3d as s3d

FRAME = ("painted_metal", "#1B1D22")
NEON_PINK = ("light", "#FF3878")
NEON_CYAN = ("light", "#38E8FF")
NEON_AMBER = ("light", "#FFB838")


def build():
    parts = []
    # Outer neon frame (540 x 80 x 780)
    parts.append(s3d.at(s3d.material(s3d.box("frame_l", 24, 24, 780), *FRAME), x=-258, y=28, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("frame_r", 24, 24, 780), *FRAME), x=258, y=28, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("frame_t", 540, 24, 24), *FRAME), y=28, z=756))
    parts.append(s3d.at(s3d.material(s3d.box("frame_b", 540, 24, 24), *FRAME), y=28, z=0))
    # Glowing tulip hurricane glass silhouette
    parts.append(s3d.at(s3d.material(s3d.box("glass_foot", 140, 16, 20), *NEON_CYAN), x=-40, y=16, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("glass_stem", 24, 16, 180), *NEON_CYAN), x=-40, y=16, z=140))
    parts.append(s3d.at(s3d.material(s3d.box("glass_bowl", 220, 16, 240), *NEON_PINK), x=-40, y=16, z=320))
    parts.append(s3d.at(s3d.material(s3d.box("glass_rim", 260, 16, 24), *NEON_CYAN), x=-40, y=16, z=560))
    # Cocktail straw and umbrella
    parts.append(s3d.at(s3d.material(s3d.box("straw", 16, 16, 260), *NEON_AMBER), x=40, y=16, z=520, ry=18))
    parts.append(s3d.at(s3d.material(s3d.box("umbrella", 160, 16, 48), *NEON_AMBER), x=-40, y=16, z=640))
    return s3d.assembly("wf_carnival_mg_hurricane_neon", *parts)
