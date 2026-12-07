"""dresser_3drawer_low_nursery — 1000x480x840 mm low birch nursery dresser on
tapered birch legs, three full box drawers with round pine knobs, front at -Y."""
import sand3d as s3d

W, D, H = 1000, 480, 840
BIRCH = ("birch", "#DFCEB5")
PINE = ("pine", "#B68754")

CAV_W, CAV_D, CAV_H = 940, 440, 215
GAP = 12


def build():
    parts = []
    # tapered birch legs z=0..90
    with s3d.facets(8):
        for sx in (-1, 1):
            for sy in (-1, 1):
                leg = s3d.at(s3d.cone(f"tapered_leg_{sx}_{sy}", 64, 90, d2=48),
                             x=sx * (W / 2 - 70), y=sy * 170, z=0)
                parts.append(s3d.material(leg, *BIRCH))

    # birch carcass y=-210..212 with three cut drawer cavities
    carcass = s3d.at(s3d.box("dresser_carcass", W, 422, H - 90), y=1, z=90)
    for i in range(3):
        zc = 110 + i * (CAV_H + GAP) + CAV_H / 2
        carcass = s3d.cut(carcass, s3d.at(
            s3d.box(f"drawer_cavity_{i}", CAV_W, 480, CAV_H), z=zc))
    parts.append(s3d.material(carcass, *BIRCH))

    for i in range(3):
        z0 = 110 + i * (CAV_H + GAP)
        body = s3d.at(s3d.box(f"drawer_box_{i}", CAV_W - 30, 424, CAV_H - 16),
                      y=-8, z=z0 + 8)
        face = s3d.at(s3d.box(f"drawer_face_{i}", CAV_W + 20, 26, CAV_H),
                      y=-227, z=z0)
        knob = s3d.at(s3d.cylinder(f"drawer_knob_{i}", 48, 36),
                      y=-232, z=z0 + CAV_H / 2, rx=90)
        drawer = s3d.group(f"drawer_{i + 1}_link",
                           s3d.material(body, *BIRCH), s3d.material(face, *BIRCH),
                           s3d.material(knob, *PINE))
        s3d.joint(f"drawer_{i + 1}", drawer, on=s3d.bbox(carcass, "-Y"),
                  kind="prismatic", axis="-Y", range=(0, 320))
        parts.append(drawer)
    return s3d.assembly("dresser_3drawer_low_nursery", *parts)
