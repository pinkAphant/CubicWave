import sand3d as s3d

SIZE = 44
DARK = ("aluminium", "#3A404A")
RED = ("aluminium", "#C9424B")
PIN = ("chrome", "#C7CDD3")


def build():
    parts = []
    for zi in range(2):
        for yi in range(2):
            for xi in range(2):
                color = RED if (xi + yi + zi) % 2 else DARK
                cube = s3d.extrude("subcube_%d%d%d" % (xi, yi, zi), s3d.rect(22, 22, chamfer=2), 22)
                parts.append(s3d.at(s3d.material(cube, *color), x=-11 + 22 * xi, y=-11 + 22 * yi, z=22 * zi))
    for y in (-11, 11):
        parts.append(s3d.at(s3d.material(s3d.box("folding_pin_hinge_%s" % y, 10, 10, 10), *PIN), y=y, z=17))
    return s3d.assembly("fidget_infinity_cube", *parts)
