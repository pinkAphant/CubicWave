"""Arcane crystal prism laser focus pedestal with swivel cradle and glowing beam."""
import sand3d as s3d

ROCK_MAT = ('rock', '#5A5E66')
BRASS_MAT = ('brass', '#D8A84E')
BEAM_MAT = ('light', '#FF48B8')


def build():
    parts = []
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("oct_plinth", 620, 120), *ROCK_MAT), z=0)
        collar = s3d.at(s3d.material(s3d.cylinder("oct_collar", 420, 80), *ROCK_MAT), z=120)
        column = s3d.at(s3d.material(s3d.cylinder("oct_column", 280, 920), *ROCK_MAT), z=200)
        parts.extend([base, collar, column])

    # Brass swivel cradle yoke
    yoke_base = s3d.at(s3d.material(s3d.box("swivel_yoke_base", 240, 240, 60), *BRASS_MAT), z=1120)
    arm_l = s3d.at(s3d.material(s3d.box("swivel_arm_l", 40, 120, 220), *BRASS_MAT), x=-110, z=1180)
    arm_r = s3d.at(s3d.material(s3d.box("swivel_arm_r", 40, 120, 220), *BRASS_MAT), x=110, z=1180)
    parts.extend([yoke_base, arm_l, arm_r])

    # Faceted glowing pink crystal prism beam
    with s3d.facets(6):
        prism = s3d.at(s3d.material(s3d.cone("crystal_prism_beam", 140, 320, d2=20), *BEAM_MAT), z=1200)
        parts.append(prism)

    return s3d.assembly("arcane_crystal_laser_pedestal", *parts)
