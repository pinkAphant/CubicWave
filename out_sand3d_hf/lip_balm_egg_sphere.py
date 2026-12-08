"""Egg-shaped twist-open balm with grip seam and exposed beeswax core."""
import sand3d as s3d

WIDTH = 38
HEIGHT = 44
PINK = ("plastic", "#F2A4B8")
WAX = ("plastic", "#F2D49B")


def build():
    with s3d.facets(16):
        lower = s3d.at(s3d.material(s3d.cone("lower_egg_shell", 30, 16, d2=WIDTH), *PINK), z=0)
        upper = s3d.at(s3d.material(s3d.cone("upper_egg_shell", WIDTH, 16, d2=24), *PINK), z=18)
        grip = s3d.at(s3d.material(s3d.cylinder("equatorial_grip_groove_pane", 36, 2), *PINK), z=16)
    with s3d.facets(8):
        balm = s3d.at(s3d.material(s3d.cone("domed_beeswax_core", 20, 10, d2=8), *WAX), z=34)
    return s3d.assembly("lip_balm_egg_sphere", lower, grip, upper, balm)
