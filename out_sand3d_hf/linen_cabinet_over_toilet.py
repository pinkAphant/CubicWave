"""linen_cabinet_over_toilet — 660x260x1740 mm over-toilet etagere, front at -Y, floor z=0."""
import sand3d as s3d

BIRCH = ("birch", "#ECE8E0")
CHROME = ("chrome", "#CFD6DD")


def build():
    parts = []
    # open lower U-leg portal: two leg panels + header, clear 590 wide x 880 tall
    for sx, tag in ((-1, "l"), (1, "r")):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"u_leg_{tag}", 35, 260, 906), x=sx * 312, z=0), *BIRCH))
    parts.append(s3d.material(
        s3d.at(s3d.box("u_header", 660, 252, 30), z=880), *BIRCH))
    # rear stabilizing stretcher at z=160
    parts.append(s3d.material(
        s3d.at(s3d.box("rear_stretcher", 624, 20, 60), y=110, z=160), *BIRCH))
    # open middle display shelf + rear connector panel up to the cupboard
    parts.append(s3d.material(
        s3d.at(s3d.box("middle_shelf", 660, 236, 30), z=906), *BIRCH))
    parts.append(s3d.material(
        s3d.at(s3d.box("mid_back_panel", 624, 18, 251), y=106, z=905), *BIRCH))
    # upper closed cupboard z=1140..1710 + crown cap to 1740
    side_panels = {}
    for sx, tag in ((-1, "l"), (1, "r")):
        side_panels[tag] = s3d.material(
            s3d.at(s3d.box(f"cab_side_{tag}", 25, 260, 585), x=sx * 317, z=1130), *BIRCH)
        parts.append(side_panels[tag])
    parts.append(s3d.material(
        s3d.at(s3d.box("cab_bottom", 620, 236, 20), z=1140), *BIRCH))
    parts.append(s3d.material(
        s3d.at(s3d.box("cab_mid_shelf", 620, 236, 18), z=1410), *BIRCH))
    parts.append(s3d.material(
        s3d.at(s3d.box("cab_back", 600, 18, 560), y=111, z=1130), *BIRCH))
    parts.append(s3d.material(
        s3d.at(s3d.box("cab_top", 660, 252, 25), z=1685), *BIRCH))
    parts.append(s3d.material(
        s3d.at(s3d.box("crown_cap", 660, 258, 34), z=1706), *BIRCH))
    # twin slatted doors hinged at the outer edges, front flush at -Y
    doors = []
    for sx, tag, jname, axis in (
            (-1, "l", "door_l", "-Z"), (1, "r", "door_r", "Z")):
        panel = s3d.material(
            s3d.at(s3d.box(f"door_{tag}", 295, 18, 520), x=sx * 152, y=-105, z=1160), *BIRCH)
        slats = [panel]
        for i in range(4):
            slats.append(s3d.material(
                s3d.at(s3d.box(f"door_slat_{tag}_{i}", 250, 10, 40),
                        x=sx * 152, y=-114, z=1215 + i * 130), *BIRCH))
        knob = s3d.at(s3d.material(
            s3d.cylinder(f"knob_{tag}", 22, 14), *CHROME), rx=90, x=sx * 45, y=-116, z=1435)
        slats.append(knob)
        leaf = s3d.group(f"{jname}_leaf", *slats)
        s3d.joint(jname, leaf, on=s3d.bbox(side_panels[tag], "-Y-Z"),
                  kind="revolute", axis=axis, range=(0, 105))
        doors.append(leaf)
    return s3d.assembly("linen_cabinet_over_toilet", *parts, *doors)
