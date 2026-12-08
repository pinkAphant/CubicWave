import sand3d as s3d

W, D, H = 280, 90, 740
RED = ("plastic", "#dc2626")
OAK = ("oak", "#c8a97e")


def build():
    parts = []
    blade_profile = s3d.poly([(-140, 20), (-130, 0), (130, 0), (140, 20), (132, 150), (85, 180), (-85, 180), (-132, 150)])
    blade = s3d.material(s3d.extrude("ribbed_red_scoop_blade", blade_profile, 50), *RED)
    parts.append(s3d.at(blade, z=0, rx=90))
    for i, x in enumerate((-96, -48, 0, 48, 96)):
        parts.append(s3d.at(s3d.material(s3d.box("scoop_reinforcing_rib_%d" % i, 12, 20, 125), *RED), x=x, y=-45, z=18))
    parts.append(s3d.at(s3d.material(s3d.box("scoop_back_socket", 70, 34, 70), *RED), y=17, z=110))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("short_oak_dowel_shaft", 36, 410), *OAK), z=165))
        outer = s3d.poly([(-70, 0), (-70, 95), (-48, 160), (-25, 190), (25, 190), (48, 160), (70, 95), (70, 0)])
        grip = s3d.extrude("open_d_ring_handle", outer, 40)
        inner = s3d.poly([(-45, 30), (-45, 90), (-28, 135), (-15, 155), (15, 155), (28, 135), (45, 90), (45, 30)])
        cutter = s3d.at(s3d.extrude("d_ring_grip_cavity", inner, 60), z=-10)
        parts.append(s3d.at(s3d.material(s3d.cut(grip, cutter), *RED), z=550, rx=90))
    return s3d.assembly("xmas_snow_shovel_kids_mini", *parts)
