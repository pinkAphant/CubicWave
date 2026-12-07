"""laundry_hamper_dual_sorter — 660x380x660 mm dual-compartment laundry sorter,
dark oak frame, two fabric liner bays, twin split padded lids hinging up at +Y."""
import sand3d as s3d

W, D, H = 660, 380, 660
OAK = ("oak", "#7B5434")
FABRIC = ("fabric", "#D7D1C5")
LID_FABRIC = ("fabric", "#8D9499")

BAY_W, BAY_D, BAY_H = 295, 320, 580


def build():
    parts = []
    # dark oak frame: corner posts z=0..620
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.material(s3d.at(
                s3d.box(f"frame_post_{sx}_{sy}", 40, 40, 620),
                x=sx * (W / 2 - 20), y=sy * (D / 2 - 20), z=0), *OAK))

    rear_anchor = None
    for sy in (-1, 1):
        for z in (20, 596):
            rail = s3d.material(s3d.at(
                s3d.box(f"frame_rail_{sy}_{z}", 600, 40, 32),
                y=sy * (D / 2 - 24), z=z), *OAK)
            if sy > 0 and z > 100:
                rear_anchor = rail
            parts.append(rail)
    for sx in (-1, 1):
        for z in (26, 590):
            parts.append(s3d.material(s3d.at(
                s3d.box(f"frame_side_rail_{sx}_{z}", 40, 360, 20),
                x=sx * (W / 2 - 24), z=z), *OAK))

    # center divider
    parts.append(s3d.material(s3d.at(
        s3d.box("center_divider", 24, D - 80, BAY_H), z=32), *OAK))

    # two fabric liner bays (open-top tubs built from 10 mm slabs)
    for sx, tag in ((-1, "l"), (1, "r")):
        bx = sx * (W / 4 + 2)
        parts.append(s3d.material(s3d.at(
            s3d.box(f"bay_floor_{tag}", BAY_W, BAY_D, 12), x=bx, z=32), *FABRIC))
        for wx, wd in ((-1, 12), (1, 12)):
            parts.append(s3d.material(s3d.at(
                s3d.box(f"bay_wall_x_{tag}_{wd}", 12, BAY_D, BAY_H - 12),
                x=bx + wx * (BAY_W / 2 - 6), z=44), *FABRIC))
        for wy, wd in ((-1, 12), (1, 12)):
            parts.append(s3d.material(s3d.at(
                s3d.box(f"bay_wall_y_{tag}_{wd}", BAY_W - 24, 12, BAY_H - 12),
                x=bx, y=wy * (BAY_D / 2 - 6), z=44), *FABRIC))

    # twin independent padded lids z=628..660
    for sx, tag, jname in ((-1, "l", "lid_l"), (1, "r", "lid_r")):
        lid = s3d.at(s3d.box(f"padded_lid_{tag}", 324, 372, 32),
                     x=sx * (W / 4 + 3), z=H - 32)
        lid_group = s3d.group(f"{jname}_link", s3d.material(lid, *LID_FABRIC))
        s3d.joint(jname, lid_group, on=s3d.bbox(rear_anchor, "+Y"),
                  kind="revolute", axis="X", range=(0, 95))
        parts.append(lid_group)
    return s3d.assembly("laundry_hamper_dual_sorter", *parts)
