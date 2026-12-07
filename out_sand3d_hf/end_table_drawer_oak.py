"""end_table_drawer_oak — 520x520x580 mm square oak sofa end table, real sliding
drawer with brass knob, lower shelf, chamfered top, floor z=0."""
import sand3d as s3d

W, D, H = 520, 520, 580
OAK = ("oak", "#A47647")
BRASS = ("brass", "#C99C3E")


def build():
    parts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            leg = s3d.at(s3d.box(f"square_leg_{sx}_{sy}", 44, 44, 380),
                         x=sx * 238, y=sy * 238, z=0)
            parts.append(s3d.material(leg, *OAK))

    shelf = s3d.at(s3d.box("lower_shelf", 450, 450, 22), z=140)
    parts.append(s3d.material(shelf, *OAK))

    apron = s3d.at(s3d.box("apron_box", 460, 460, 170), z=380)
    apron = s3d.cut(apron, s3d.at(
        s3d.box("drawer_cavity", 420, 480, 130), z=395))
    parts.append(s3d.material(apron, *OAK))

    top = s3d.at(s3d.chamfer(s3d.box("oak_tabletop", W, D, 30), 6), z=550)
    parts.append(s3d.material(top, *OAK))

    z0 = 395
    bin_ = s3d.at(s3d.box("drawer_bin", 400, 400, 106), y=0, z=z0 + 12)
    face = s3d.at(s3d.box("drawer_face", 416, 20, 126), y=-240, z=z0)
    with s3d.facets(8):
        knob = s3d.at(s3d.sphere("brass_knob", 20), y=-250, z=z0 + 63)
    drawer = s3d.group("drawer_top_link", s3d.material(bin_, *OAK),
                       s3d.material(face, *OAK), s3d.material(knob, *BRASS))
    s3d.joint("drawer_top", drawer, on=s3d.bbox(apron, "-Y"),
              kind="prismatic", axis="-Y", range=(0, 280))
    parts.append(drawer)
    return s3d.assembly("end_table_drawer_oak", *parts)
