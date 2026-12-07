"""curtain_valance_box_1600 — tailored fabric-upholstered window cornice.

1620x150x280mm, wall back at +Y, open underside to conceal blinds/curtains,
front at -Y. Inverted U-box pine frame wrapped in pleated sage fabric
(fabric #6E8072) with stepped horizontal welt piping trim along the top front
and a scalloped bottom edge.
"""
import sand3d as s3d

W, T, H = 1620, 150, 280
PINE = ("pine", "#C9A876")
FABRIC = ("fabric", "#6E8072")
WELT = ("fabric", "#5B6B5F")


def build():
    parts = []
    # pine frame (inner support)
    parts.append(s3d.material(
        s3d.at(s3d.box("pine_front_board", W - 28, 30, 262), y=-50, z=4),
        *PINE,
    ))
    parts.append(s3d.material(
        s3d.at(s3d.box("pine_top_board", W - 28, 104, 26), y=14, z=240),
        *PINE,
    ))
    for sx in (-1, 1):
        parts.append(s3d.material(
            s3d.at(s3d.box("pine_side_%s" % ("l" if sx < 0 else "r"), 26,
                           104, 240), x=sx * (W / 2 - 27), y=14, z=0), *PINE,
        ))

    # fabric shell
    parts.append(s3d.material(
        s3d.at(s3d.box("fabric_front", W, 20, H), y=-65, z=0), *FABRIC,
    ))
    parts.append(s3d.material(
        s3d.at(s3d.box("fabric_top", W, 124, 14), y=4, z=266), *FABRIC,
    ))
    for sx in (-1, 1):
        parts.append(s3d.material(
            s3d.at(s3d.box("fabric_side_%s" % ("l" if sx < 0 else "r"), 14,
                           124, 266), x=sx * (W / 2 - 7), y=4, z=0), *FABRIC,
        ))

    # stepped welt piping along the top front
    with s3d.facets(8):
        parts.append(s3d.material(
            s3d.at(s3d.cylinder("welt_piping_upper", 16, W - 60), x=-(W - 60) / 2, y=-76,
                   z=266, ry=90), *WELT,
        ))
        parts.append(s3d.material(
            s3d.at(s3d.cylinder("welt_piping_lower", 12, W - 60), x=-(W - 60) / 2, y=-75,
                   z=244, ry=90), *WELT,
        ))

    # scalloped bottom edge
    n_sc = 7
    for i in range(n_sc):
        x = -W / 2 + (i + 0.5) * W / n_sc
        with s3d.facets(6):
            parts.append(s3d.material(
                s3d.at(s3d.cylinder("scallop_%02d" % i, 88, 14), x=x, y=-83,
                       z=48, rx=-90), *FABRIC,
            ))

    return s3d.assembly("curtain_valance_box_1600", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/curtain_valance_box_1600.glb")
