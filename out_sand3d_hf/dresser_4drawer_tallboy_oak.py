"""dresser_4drawer_tallboy_oak — 860x480x1140 mm oak tallboy chest, recessed
plinth, chamfered overhanging top slab, four box drawers with twin
brushed-steel bar pulls, front at -Y."""
import sand3d as s3d

W, D, H = 860, 480, 1140
OAK = ("oak", "#A57848")
STEEL = ("brushed_steel", "#A4ACB3")

CAV_W, CAV_D, CAV_H = 800, 440, 230
GAP = 10


def build():
    parts = []
    # recessed plinth base
    parts.append(s3d.material(s3d.at(
        s3d.box("recessed_plinth", W - 60, 380, 80), z=0), *OAK))

    # oak carcass y=-214..214 with four uniform drawer cavities
    carcass = s3d.at(s3d.box("tallboy_carcass", W, 428, H - 80 - 44), z=80)
    for i in range(4):
        zc = 95 + i * (CAV_H + GAP) + CAV_H / 2
        carcass = s3d.cut(carcass, s3d.at(
            s3d.box(f"drawer_cavity_{i}", CAV_W, 440, CAV_H), y=-10, z=zc))
    parts.append(s3d.material(carcass, *OAK))

    # chamfered top slab z=1088..1140 (top surface z=1140)
    parts.append(s3d.material(s3d.chamfer(s3d.at(
        s3d.box("top_slab", W - 8, 420, 52), z=1088), 8), *OAK))

    for i in range(4):
        z0 = 95 + i * (CAV_H + GAP)
        body = s3d.at(s3d.box(f"drawer_box_{i}", CAV_W - 30, 434, CAV_H - 16),
                      y=-9, z=z0 + 8)
        face = s3d.at(s3d.box(f"drawer_face_{i}", CAV_W + 20, 26, CAV_H),
                      y=-227, z=z0)
        pulls = []
        for px in (-200, 200):
            pulls.append(s3d.material(s3d.at(
                s3d.box(f"bar_pull_{i}_{px}", 140, 26, 22),
                x=px, y=-253, z=z0 + CAV_H / 2), *STEEL))
        drawer = s3d.group(f"drawer_{i + 1}_link",
                           s3d.material(body, *OAK), s3d.material(face, *OAK),
                           *pulls)
        s3d.joint(f"drawer_{i + 1}", drawer, on=s3d.bbox(carcass, "-Y"),
                  kind="prismatic", axis="-Y", range=(0, 320))
        parts.append(drawer)
    return s3d.assembly("dresser_4drawer_tallboy_oak", *parts)
