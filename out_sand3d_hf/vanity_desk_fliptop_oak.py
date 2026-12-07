"""vanity_desk_fliptop_oak — 920x460x760 mm flip-top oak vanity, jewelry tray, side drawer, mirror lid."""
import sand3d as s3d

OAK = ("oak", "#A67948")
GLASS = ("glass", "#D0DFE8")
VELVET = ("velvet", "#8E3B46")


def _leg(x, y):
    return s3d.at(
        s3d.material(s3d.box("splayed_leg", 42, 42, 614), *OAK),
        x=x, y=y, z=0,
    )


def build():
    legs = [_leg(sx * 439, sy * 178) for sx in (-1, 1) for sy in (-1, 1)]

    apron = s3d.at(s3d.material(s3d.box("desk_apron", 870, 420, 133), *OAK), z=606)

    tray_cut = s3d.at(s3d.box("tray_cavity_tool", 480, 380, 95), x=-165, z=636)
    apron = s3d.cut(apron, tray_cut)
    drawer_cut = s3d.at(s3d.box("drawer_cavity_tool", 320, 400, 110), x=250, z=621)
    apron = s3d.cut(apron, drawer_cut)

    tray_parts = [apron]
    for dx in (-245, -85):
        div = s3d.at(s3d.material(s3d.box("tray_divider", 10, 360, 80), *OAK), x=dx, z=648)
        tray_parts.append(div)
    liner = s3d.at(s3d.material(s3d.box("tray_liner", 470, 370, 16), *VELVET), x=-165, z=636)
    tray_parts.append(liner)

    # sliding drawer (right)
    drawer_box = s3d.at(s3d.material(s3d.box("drawer_box", 300, 380, 100), *OAK), x=250, z=626)
    drawer_face = s3d.at(s3d.material(s3d.box("drawer_front", 320, 16, 110), *OAK), x=250, y=-212, z=621)
    pull = s3d.at(s3d.material(s3d.cylinder("drawer_pull", 24, 10), *OAK), x=250, y=-218, z=673, rx=90)
    drawer = s3d.group("drawer_r_group", drawer_box, drawer_face, pull)
    s3d.joint("drawer_r", drawer, on=s3d.bbox(apron, "+X-Z"), kind="prismatic", axis="-Y", range=(0, 260))

    # flip-top lid with mirror (left)
    lid = s3d.at(s3d.material(s3d.box("flip_lid", 520, 460, 25), *OAK), x=-175, z=735)
    mirror = s3d.at(s3d.material(s3d.box("mirror_pane", 470, 410, 8), *GLASS), x=-175, z=733)
    lid_asm = s3d.group("lid_mirror_group", lid, mirror)
    s3d.joint("lid_mirror", lid_asm, on=s3d.bbox(apron, "-X-Z"), kind="revolute", axis="X", range=(0, 95))

    return s3d.assembly("vanity_desk_fliptop_oak", *legs, *tray_parts, drawer, lid_asm)
