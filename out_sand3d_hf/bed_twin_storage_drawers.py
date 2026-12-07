"""bed_twin_storage_drawers — 1080x2020x920 mm twin captain's storage bed,
three side sliding drawers opening toward -X, panelled oak headboard at +Y."""
import sand3d as s3d

W, D, H = 1080, 2020, 920
OAK = ("oak", "#A67949")
FOAM = ("foam", "#EDE9E0")

BASE_W, BASE_H = 1060, 360
CAV_W, CAV_D, CAV_H = 590, 560, 260


def build():
    parts = []
    # boxed oak platform base 2012 deep with three real -X-side drawer cavities
    base = s3d.at(s3d.box("oak_platform_base", BASE_W, 2012, BASE_H), z=0)
    for i in range(3):
        y = -600 + i * 600
        base = s3d.cut(base, s3d.at(
            s3d.box(f"cavity_cut_{i}", CAV_W, CAV_D, CAV_H),
            x=-(BASE_W / 2) + CAV_W / 2, y=y, z=50))
    parts.append(s3d.material(base, *OAK))

    # solid panelled oak headboard at +Y (raised z=40..920 so its floor face
    # never overlaps the base floor face; overlaps base sides volumetrically)
    hb = s3d.at(s3d.box("headboard", W, 60, 880), y=984, z=40)
    parts.append(s3d.material(hb, *OAK))
    for z in (240, 520):
        parts.append(s3d.material(s3d.at(
            s3d.box(f"hb_panel_{z}", W - 140, 10, 170), y=951, z=z), *OAK))

    # three box drawers with recessed finger pulls, sliding -X
    for i in range(3):
        y = -600 + i * 600
        body = s3d.at(s3d.box(f"drawer_body_{i}", CAV_W - 20, CAV_D - 20, CAV_H - 20),
                      x=-233, y=y, z=60)
        face = s3d.at(s3d.box(f"drawer_face_{i}", 22, CAV_D, CAV_H - 8),
                      x=-525, y=y, z=54)
        pull = s3d.at(s3d.box(f"drawer_pull_{i}", 12, 220, 40),
                      x=-534, y=y, z=CAV_H / 2 + 60)
        drawer = s3d.group(f"under_drawer_{i + 1}_link",
                           s3d.material(body, *OAK), s3d.material(face, *OAK),
                           s3d.material(pull, *OAK))
        s3d.joint(f"under_drawer_{i + 1}", drawer,
                  on=s3d.bbox(base, "-X"), kind="prismatic", axis="-X", range=(0, 420))
        parts.append(drawer)

    # bare chamfered twin mattress (10 mm toward headboard) z=360..580
    parts.append(s3d.material(s3d.chamfer(s3d.at(
        s3d.box("twin_mattress", 990, 1900, 220), y=10, z=360), 20), *FOAM))
    return s3d.assembly("bed_twin_storage_drawers", *parts)
