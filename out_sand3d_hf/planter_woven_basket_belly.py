"""planter_woven_basket_belly — woven belly basket cachepot with loop handles.

380x380x340mm, floor z=0. 12-facet lofted double-taper hollow basket
(d_bot=260 d_mid=380 d_top=310 h=300, pine #C49B65 upper half, painted_metal
#EFECE6 dip-painted lower half) with real hollow interior and twin arched
handles peaking at z=340.
"""
import sand3d as s3d

W, D, H = 380, 380, 340
PINE = ("pine", "#C49B65")
PAINT = ("painted_metal", "#EFECE6")

BASKET_H = 300
MID_Z = 160


def build():
    parts = []
    with s3d.facets(12):
        lower = s3d.material(
            s3d.at(s3d.shell(s3d.cone("basket_lower", 260, MID_Z, d2=380),
                             12, open="+Z"), z=0), *PAINT)
        upper = s3d.material(
            s3d.at(s3d.shell(s3d.cone("basket_upper", 380, BASKET_H - MID_Z,
                                      d2=310), 12, open="+Z"), z=MID_Z - 8),
            *PINE)
        collar = s3d.material(
            s3d.at(s3d.tube("basket_rim_collar", 316, 290, 24), z=286),
            *PINE)

    # twin loop handles rising to z=340, mounted on the rim collar
    for i, (mw, md) in enumerate(((130, 50), (50, 130))):
        for sx in (-1, 1):
            px, py = (sx * 90, 0) if i == 0 else (0, sx * 90)
            parts.append(s3d.material(
                s3d.at(s3d.box("handle_post_%d_%d" % (i, sx),
                               16 if i == 0 else 12, 12 if i == 0 else 16, 20),
                       x=px, y=py, z=318), *PINE))
        parts.append(s3d.material(
            s3d.at(s3d.box("handle_grip_%d" % i,
                           188 if i == 0 else 16, 16 if i == 0 else 188, 10),
                   z=330 if i == 0 else 326), *PINE))
        for sx in (-1, 1):
            px, py = (sx * 90, 0) if i == 0 else (0, sx * 90)
            parts.append(s3d.material(
                s3d.at(s3d.box("handle_mount_%d_%d" % (i, sx), mw, md, 28),
                       x=px, y=py, z=296), *PINE))

    return s3d.assembly("planter_woven_basket_belly", lower, upper, collar,
                        *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/planter_woven_basket_belly.glb")
