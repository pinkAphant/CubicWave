"""Rustic wheelbarrow packed with six glowing jack-o'-lanterns (680x1120x640 mm)."""
import sand3d as s3d

TRAY = ("painted_metal", "#384E3C")
OAK = ("oak", "#6E492B")
STEEL = ("steel", "#3A3F45")
PUMPKIN = ("light", "#FF9824")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("wheel", 260, 60), *OAK), x=-30, y=-430, z=130, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("axle", 30, 120), *STEEL), x=-60, y=-430, z=130, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("leg_f", 40, 40, 260), *STEEL), x=-180, y=-260, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("leg_b", 40, 40, 260), *STEEL), x=180, y=260, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("tray_floor", 420, 760, 24), *TRAY), z=260))
    parts.append(s3d.at(s3d.material(s3d.box("tray_side_l", 24, 760, 200), *TRAY), x=-210, z=284))
    parts.append(s3d.at(s3d.material(s3d.box("tray_side_r", 24, 760, 200), *TRAY), x=210, z=284))
    parts.append(s3d.at(s3d.material(s3d.box("tray_front", 444, 24, 200), *TRAY), y=-380, z=284))
    parts.append(s3d.at(s3d.material(s3d.box("tray_back", 444, 24, 200), *TRAY), y=380, z=284))
    parts.append(s3d.at(s3d.material(s3d.box("handle_l", 40, 360, 40), *OAK), x=-190, y=560, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("handle_r", 40, 360, 40), *OAK), x=190, y=560, z=420))
    with s3d.facets(8):
        for i, (px, py, pz) in enumerate(((-90, -180, 284), (90, -160, 284), (0, 20, 284), (-80, 200, 284), (80, 180, 380), (0, -40, 380))):
            parts.append(s3d.at(s3d.material(s3d.sphere("pumpkin_%d" % i, 170), *PUMPKIN), x=px, y=py, z=pz))
    return s3d.assembly("sd_jack_lantern_cluster_wheelbarrow_overflow", *parts)
