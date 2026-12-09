"""Mossy Stone Druid Portal Arch 1920x680x2280 mm seated at z=0."""
import sand3d as s3d

ROCK_MAT = ('rock', '#727674')
MOSS_MAT = ('moss', '#467838')
GLOW_MAT = ('light', '#58ffa8')


def build():
    parts = []
    # Left and right megalithic pillar bases + shafts
    for side, px in [("left", -720), ("right", 720)]:
        base = s3d.at(s3d.material(s3d.box(f"pillar_base_{side}", 480, 680, 220), *ROCK_MAT), x=px, z=0)
        shaft = s3d.at(s3d.material(s3d.box(f"pillar_shaft_{side}", 380, 520, 1680), *ROCK_MAT), x=px, z=220)
        parts.extend([base, shaft])

    # Lintel beam + mossy crown
    lintel = s3d.at(s3d.material(s3d.box("portal_lintel", 1920, 560, 320), *ROCK_MAT), z=1900)
    crown_moss = s3d.at(s3d.material(s3d.box("crown_moss", 1920, 580, 60), *MOSS_MAT), z=2220)
    parts.extend([lintel, crown_moss])

    # Shimmering druidic mist veil inside archway
    veil = s3d.at(s3d.material(s3d.box("mist_veil", 1060, 40, 1680), *GLOW_MAT), z=220)
    parts.append(veil)

    # Mossy vine patches on pillars
    for side, px in [("left", -720), ("right", 720)]:
        vine = s3d.at(s3d.material(s3d.box(f"pillar_moss_{side}", 400, 540, 240), *MOSS_MAT), x=px, z=1660)
        parts.append(vine)

    return s3d.assembly("druid_mossy_arch_portal", *parts)
