"""laundry_hamper_slatted_hinged — 480x360x640 mm slatted pine laundry hamper,
hollow interior fabric liner cavity, chamfered lid with finger notch at -Y."""
import sand3d as s3d

W, D, H = 480, 360, 640
PINE = ("pine", "#C49A64")
FABRIC = ("fabric", "#ECE6DA")

CAV_W, CAV_D, CAV_H = 410, 290, 540


def build():
    parts = []
    # four corner posts
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.material(s3d.at(
                s3d.box(f"corner_post_{sx}_{sy}", 32, 32, H - 30),
                x=sx * (W / 2 - 16), y=sy * (D / 2 - 16), z=0), *PINE))

    # slatted ventilation rails on all four faces
    rear_anchor = None
    for sy, tag in ((-1, "f"), (1, "b")):
        for i, z in enumerate((60, 165, 270, 375, 480)):
            slat = s3d.material(s3d.at(
                s3d.box(f"slat_{tag}_{i}", W - 64, 20, 90),
                y=sy * (D / 2 - 26), z=z), *PINE)
            if tag == "b" and i == 4:
                rear_anchor = slat
            parts.append(slat)
    for sx, tag in ((-1, "l"), (1, "r")):
        for i, z in enumerate((60, 165, 270, 375, 480)):
            parts.append(s3d.material(s3d.at(
                s3d.box(f"side_slat_{tag}_{i}", 20, D - 64, 90),
                x=sx * (W / 2 - 26), z=z), *PINE))

    # hollow interior fabric liner bag
    liner = s3d.shell(s3d.at(s3d.box("fabric_liner", CAV_W, CAV_D, CAV_H), z=30),
                      10, open="+Z")
    parts.append(s3d.material(liner, *FABRIC))

    # chamfered lid z=610..640 with carved front finger notch
    lid = s3d.at(s3d.box("hamper_lid", W, D, 30), z=H - 30)
    lid = s3d.cut(lid, s3d.at(s3d.box("finger_notch_cut", 120, 60, 40),
                              y=-D / 2 + 20, z=H - 16))
    lid = s3d.chamfer(lid, 8, edges="all")
    lid_group = s3d.group("lid_hinge_link", s3d.material(lid, *PINE))
    s3d.joint("lid_hinge", lid_group, on=s3d.bbox(rear_anchor, "+Y+Z"),
              kind="revolute", axis="X", range=(0, 95))
    parts.append(lid_group)
    return s3d.assembly("laundry_hamper_slatted_hinged", *parts)
