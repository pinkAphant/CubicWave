"""Palm-sized gyroscopic wrist-trainer sphere with glass shell and brass rotor."""
import sand3d as s3d

GLASS = ("glass", "#DCEEF5")
GRIP = ("rubber", "#2A4E8C")
BRASS = ("brass", "#D4AA46")

WIDTH = 74
DEPTH = 74
HEIGHT = 72


def build():
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("grip_base", 62, 22), *GRIP), z=0)
        band = s3d.at(s3d.material(s3d.cylinder("grip_band", 74, 10), *GRIP), z=22)
        rotor = s3d.at(s3d.material(s3d.sphere("brass_rotor", 52), *BRASS), z=10)
        dome = s3d.at(s3d.material(s3d.dome("glass_dome", 74, 40), *GLASS), z=32)

    return s3d.assembly("gyro_wrist_ball", base, band, rotor, dome)
