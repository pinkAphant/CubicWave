"""chest_blanket_hope_pine — 1120x480x520 mm pine blanket hope chest with real
hollow interior cavity, four notched corner feet, brass bail handles, and a
hinged overhanging lid."""
import sand3d as s3d

W, D, H = 1120, 480, 520
PINE = ("pine", "#BA8D57")
BRASS = ("brass", "#C99A3B")

BODY_W, BODY_D, BODY_H = 1080, 450, 470
CAV_W, CAV_D, CAV_H = 1020, 390, 390


def build():
    parts = []
    # paneled pine box body z=0..470 with hollow blanket cavity and notched feet
    body = s3d.at(s3d.box("chest_body", BODY_W, BODY_D, BODY_H), z=0)
    body = s3d.cut(body, s3d.at(s3d.box("chest_cavity", CAV_W, CAV_D, CAV_H), z=40))
    for sx in (-1, 1):
        for sy in (-1, 1):
            body = s3d.cut(body, s3d.at(
                s3d.box(f"foot_notch_{sx}_{sy}", 140, 150, 40),
                x=sx * (BODY_W / 2 - 70), y=sy * (BODY_D / 2 - 75), z=20))
    parts.append(s3d.material(body, *PINE))

    # recessed front panel frames at -Y
    for px in (-280, 280):
        parts.append(s3d.material(s3d.at(
            s3d.box(f"front_panel_stile_{px}", 420, 12, 330), x=px, y=-233, z=85), *PINE))
    parts.append(s3d.material(s3d.at(
        s3d.box("front_panel_center", 380, 10, 310), y=-228, z=100), *PINE))

    # brass side bail handles (kept inside the 1120 mm envelope)
    for sx, tag in ((-1, "l"), (1, "r")):
        with s3d.facets(8):
            bail = s3d.wire(f"bail_handle_{tag}",
                            [(sx * 540, -110, 320),
                             (sx * 552, 0, 262),
                             (sx * 540, 110, 320)], 16)
            parts.append(s3d.material(bail, *BRASS))
        for py in (-110, 110):
            parts.append(s3d.material(s3d.at(
                s3d.box(f"bail_mount_{tag}_{py}", 16, 50, 50),
                x=sx * (BODY_W / 2 + 6), y=py, z=320), *BRASS))

    # overhanging chamfered lid z=470..520, hinges open along +Y rear edge
    lid = s3d.at(s3d.box("chest_lid_slab", W, D, 50), z=BODY_H)
    lid = s3d.chamfer(lid, 10, edges="all")
    lid_group = s3d.group("chest_lid_link", s3d.material(lid, *PINE))
    s3d.joint("chest_lid", lid_group, on=s3d.bbox(body, "+Y+Z"),
              kind="revolute", axis="X", range=(0, 92))
    parts.append(lid_group)
    return s3d.assembly("chest_blanket_hope_pine", *parts)
