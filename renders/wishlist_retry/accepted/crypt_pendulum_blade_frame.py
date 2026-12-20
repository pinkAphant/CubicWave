"""crypt_pendulum_blade_frame — 1480x760x2380 mm dungeon pendulum blade frame.

Heavy oak timber archway (two 180x180x2200 posts at x=±650, 1480x180x180
lintel at z=2200..2380) supporting a pivoted steel arm (120x120x1200,
z=1000..2200) and a crescent chrome axe blade (240x40x560, z=440..1000).
"""
import sand3d as s3d

OAK = ("oak", "#5E3E28")
STEEL = ("steel", "#383E46")
CHROME = ("chrome", "#CFD8E0")


def build():
    post_l = s3d.material(s3d.at(s3d.box("frame_post_l", 180, 180, 2200), x=-650, z=0), *OAK)
    post_r = s3d.material(s3d.at(s3d.box("frame_post_r", 180, 180, 2200), x=650, z=0), *OAK)
    lintel = s3d.material(s3d.at(s3d.box("frame_lintel", 1480, 180, 180), z=2200), *OAK)
    arm = s3d.material(s3d.at(s3d.box("pendulum_arm", 120, 120, 1200), z=1000), *STEEL)
    blade = s3d.material(s3d.at(s3d.box("axe_blade", 240, 40, 560), z=440), *CHROME)
    return s3d.assembly("crypt_pendulum_blade_frame", post_l, post_r, lintel, arm, blade)
