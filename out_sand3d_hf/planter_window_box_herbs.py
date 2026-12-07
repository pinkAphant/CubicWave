"""planter_window_box_herbs — pine windowsill herb box with basil/rosemary/thyme.

820x220x300mm, window back at +Y, base z=0. Slatted pine trough
(820x220x170, pine #BA8E58) with steel corner brackets (steel #30343A) and
soil (soil #3E2B1E); basil mounds left (#3D8A3C), rosemary sprigs center
(#4A7A58) reaching z=300, cascading thyme right (#528C4A).
"""
import sand3d as s3d

W, D, H = 820, 220, 300
PINE = ("pine", "#BA8E58")
STEEL = ("steel", "#30343A")
SOIL = ("soil", "#3E2B1E")
BASIL = ("leaf", "#3D8A3C")
ROSEMARY = ("leaf", "#4A7A58")
THYME = ("leaf", "#528C4A")

BOX_H = 170


def build():
    parts = []
    # slatted trough: bottom, two long side walls, two end walls
    parts.append(s3d.material(
        s3d.at(s3d.box("trough_bottom", 800, 190, 22), z=10), *PINE))
    for i, sy in enumerate((-1, 1)):
        parts.append(s3d.material(
            s3d.at(s3d.box("side_wall_%d" % i, 750, 18, BOX_H - 36),
                   y=sy * (101 - 9), z=28), *PINE))
    for i, sx in enumerate((-1, 1)):
        parts.append(s3d.material(
            s3d.at(s3d.box("end_wall_%d" % i, 18, 184, BOX_H - 36),
                   x=sx * (410 - 12), z=28), *PINE))
        for j, sy in enumerate((-1, 1)):
            parts.append(s3d.material(
                s3d.at(s3d.box("corner_bracket_%d_%d" % (i, j), 30, 26, BOX_H),
                       x=sx * (410 - 15), y=sy * (110 - 13), z=0), *STEEL))

    parts.append(s3d.material(
        s3d.at(s3d.box("soil_bed", 744, 170, 30), z=124), *SOIL))

    with s3d.facets(8):
        # basil: broad mounded domes, left (staggered bases avoid coplanar tops)
        for i, (dx, dy, dd) in enumerate(((-40, 0, 130), (30, 20, 110),
                                          (-10, -30, 95), (60, -20, 85))):
            parts.append(s3d.material(
                s3d.at(s3d.dome("basil_%d" % i, dd, 70),
                       x=-260 + dx, y=dy, z=120 - i * 6), *BASIL))
        # rosemary: tall spiky sprigs, center, tips at z=300
        for i, (dx, dy) in enumerate(((-40, 0), (0, 25), (30, -15),
                                      (-10, -30), (50, 20))):
            parts.append(s3d.material(
                s3d.at(s3d.cone("rosemary_%d" % i, 34, 172),
                       x=dx, y=dy, z=128), *ROSEMARY))
        # thyme: cascading bush over the right front edge
        for i, (dx, dy, dz) in enumerate(((0, 0, 0), (35, -15, -24),
                                          (-30, -25, -34), (15, -40, -48),
                                          (45, 15, -18))):
            parts.append(s3d.material(
                s3d.at(s3d.sphere("thyme_%d" % i, 86 - i * 6),
                       x=260 + dx, y=dy, z=150 + dz), *THYME))

    return s3d.assembly("planter_window_box_herbs", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/planter_window_box_herbs.glb")
