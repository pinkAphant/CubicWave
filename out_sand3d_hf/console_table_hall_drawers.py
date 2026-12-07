"""console_table_hall_drawers — 1320x380x780 mm narrow hallway console table,
three sliding box drawers, lower stretcher shelf, chamfered walnut top."""
import sand3d as s3d

W, D, H = 1320, 380, 780
WALNUT = ("walnut", "#563620")
BRASS = ("brass", "#CFA13E")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            for sy in (-1, 1):
                leg = s3d.at(
                    s3d.cone(f"tapered_leg_{sx}_{sy}", 56, 748, d2=44),
                    x=sx * 630, y=sy * 160, z=0)
                parts.append(s3d.material(leg, *WALNUT))

    stretcher = s3d.at(s3d.box("stretcher_shelf", 1220, 300, 24), z=160)
    parts.append(s3d.material(stretcher, *WALNUT))

    apron = s3d.at(s3d.box("apron_box", 1230, 320, 164), z=580)
    names = ("l", "c", "r")
    for i, sx in enumerate((-1, 0, 1)):
        apron = s3d.cut(apron, s3d.at(
            s3d.box(f"drawer_bay_{names[i]}", 380, 340, 130),
            x=sx * 405, z=590))
    parts.append(s3d.material(apron, *WALNUT))

    top = s3d.at(s3d.chamfer(s3d.box("console_top", W, D, 32), 6), z=748)
    parts.append(s3d.material(top, *WALNUT))

    for i, sx in enumerate((-1, 0, 1)):
        z0 = 590
        bin_ = s3d.at(s3d.box(f"drawer_bin_{names[i]}", 360, 300, 108),
                      x=sx * 405, y=0, z=z0 + 11)
        face = s3d.at(s3d.box(f"drawer_face_{names[i]}", 372, 20, 124),
                      x=sx * 405, y=-160, z=z0)
        with s3d.facets(8):
            pull = s3d.at(s3d.torus(f"brass_pull_{names[i]}", 60, 11),
                          x=sx * 405, y=-161, z=z0 + 62, rx=90)
        drawer = s3d.group(f"drawer_{names[i]}_link",
                           s3d.material(bin_, *WALNUT),
                           s3d.material(face, *WALNUT),
                           s3d.material(pull, *BRASS))
        s3d.joint(f"drawer_{names[i]}", drawer, on=s3d.bbox(apron, "-Y"),
                  kind="prismatic", axis="-Y", range=(0, 220))
        parts.append(drawer)
    return s3d.assembly("console_table_hall_drawers", *parts)
