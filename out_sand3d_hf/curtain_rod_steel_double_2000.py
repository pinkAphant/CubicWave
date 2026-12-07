"""curtain_rod_steel_double_2000 — matte black steel double curtain rod.

2060x155x80mm, wall back at +Y, front at -Y. Three heavy wall brackets
(x=-900, 0, +900, steel #2A2E33) holding a rear slender sheer rod (d=18mm)
and a front primary rod (d=28mm L=1940mm, s3d.facets(10)) finished with
beveled drum end caps (d=52mm).
"""
import sand3d as s3d

W, T, H = 2060, 155, 80
STEEL = ("steel", "#2A2E33")

ROD_Z = 40
FRONT_Y = -49
REAR_Y = 20


def build():
    with s3d.facets(10):
        rear = s3d.material(
            s3d.at(s3d.cylinder("sheer_rod_rear", 18, 1940), x=-970,
                   y=REAR_Y, z=ROD_Z, ry=90), *STEEL,
        )
        front = s3d.material(
            s3d.at(s3d.cylinder("primary_rod_front", 28, 1940), x=-970,
                   y=FRONT_Y, z=ROD_Z, ry=90), *STEEL,
        )
        caps = []
        for sx in (-1, 1):
            caps.append(s3d.material(
                s3d.at(s3d.cylinder("drum_cap_%s" % ("l" if sx < 0 else "r"),
                                    56, 72), x=sx * 994 - 36, y=FRONT_Y, z=ROD_Z,
                       ry=90), *STEEL,
            ))

    parts = [rear, front] + caps
    for i, bx in enumerate((-900, 0, 900)):
        arm = s3d.material(
            s3d.at(s3d.box("bracket_arm_%d" % i, 30, 104, 18), x=bx,
                   y=2, z=ROD_Z - 9), *STEEL,
        )
        plate = s3d.material(
            s3d.at(s3d.box("bracket_plate_%d" % i, 30, 26, 80), x=bx,
                   y=66, z=0), *STEEL,
        )
        parts.extend((arm, plate))
    return s3d.assembly("curtain_rod_steel_double_2000", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/curtain_rod_steel_double_2000.glb")
