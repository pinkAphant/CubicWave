"""Skeletal claw torch post with five bony fingers gripping a glowing flame bowl."""
import sand3d as s3d

ROCK_MAT = ('rock', '#525558')
IRON_MAT = ('steel', '#2A2E34')
BONE_MAT = ('ceramic', '#DDD6C4')
FLAME_MAT = ('light', '#FF5A1E')

HEIGHT = 1950


def build():
    parts = []
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder('stone_base', 380, 120), *ROCK_MAT), z=0)
        parts.append(base)

        # Twisted iron shaft built from 3 offset segments
        for i, (sz, sx, sy, h_seg) in enumerate([(120, 0, 0, 620), (720, 18, -12, 580), (1260, -14, 16, 420)]):
            seg = s3d.at(s3d.material(s3d.cylinder(f'iron_shaft_{i}', sz, h_seg), *IRON_MAT), x=sx, y=sy, z=sz)
            parts.append(seg)

        # Collar holding the claw fingers
        collar = s3d.at(s3d.material(s3d.cylinder('claw_collar', 140, 60), *IRON_MAT), z=1660)
        parts.append(collar)

        # Five bony claw fingers gripping the flame bowl
        for i in range(5):
            ang = i * 72
            finger = s3d.at(
                s3d.material(s3d.box(f'bone_claw_{i}', 34, 34, 160), *BONE_MAT),
                x=0, y=68, z=1700, rz=ang,
            )
            parts.append(finger)

        # Glowing flame bowl and flame tip
        bowl = s3d.at(s3d.material(s3d.cylinder('flame_bowl', 160, 90), *IRON_MAT), z=1820)
        flame = s3d.at(s3d.material(s3d.cone('flame_core', 110, 140, d2=16), *FLAME_MAT), z=1810)
        parts.extend([bowl, flame])

    return s3d.assembly('sd_spooky_streetlamp_skeleton_hand_torch', *parts)
