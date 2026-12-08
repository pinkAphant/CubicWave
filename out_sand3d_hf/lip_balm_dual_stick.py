"""Double-ended tinted lip balm wand with brass center collar."""
import sand3d as s3d

DIAMETER = 22
HEIGHT = 92
BRASS = ("brass", "#D6B04E")
BERRY = ("glossy_plastic", "#8C2B42")
PINK = ("glossy_plastic", "#E88496")


def build():
    with s3d.facets(16):
        lower_cap = s3d.at(s3d.material(s3d.cylinder("berry_lower_cap", DIAMETER, 38), *BERRY), z=0)
        collar = s3d.at(s3d.material(s3d.cylinder("brass_center_collar", DIAMETER, 16), *BRASS), z=38)
        upper_cap = s3d.at(s3d.material(s3d.cylinder("rose_upper_cap", DIAMETER, 38), *PINK), z=54)
    return s3d.assembly("lip_balm_dual_stick", lower_cap, collar, upper_cap)
