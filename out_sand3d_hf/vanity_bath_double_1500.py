"""Master bathroom 1500mm double-sink marble-top vanity with 4 doors and 2 drawers."""
import sand3d as s3d

BIRCH = ("birch", "#EFECE6")
MARBLE = ("marble", "#EAE7E0")
CERAMIC = ("ceramic", "#F7F8F9")
CHROME = ("chrome", "#D0D7DE")

WIDTH = 1520
DEPTH = 540
CAB_H = 810


def build():
    parts = []
    # Recessed plinth at z=0..90
    plinth = s3d.at(
        s3d.material(s3d.box("vanity_plinth", WIDTH - 40, DEPTH - 60, 90), *BIRCH),
        y=20,
        z=0,
    )
    parts.append(plinth)

    # Birch carcass (z=90..810) hollowed into left cabinet, center 2 drawer bays, right cabinet
    cab_outer = s3d.at(
        s3d.material(s3d.box("vanity_carcass", WIDTH, DEPTH - 32, CAB_H - 90), *BIRCH),
        y=16,
        z=90,
    )
    cut_l = s3d.at(s3d.box("vanity_cav_l", 540, 460, 680), x=-460, y=-10, z=110)
    cut_r = s3d.at(s3d.box("vanity_cav_r", 540, 460, 680), x=460, y=-10, z=110)
    cut_c1 = s3d.at(s3d.box("vanity_cav_c1", 300, 460, 310), x=0, y=-10, z=110)
    cut_c2 = s3d.at(s3d.box("vanity_cav_c2", 300, 460, 310), x=0, y=-10, z=450)
    carcass = s3d.cut(cab_outer, cut_l, cut_r, cut_c1, cut_c2)
    parts.append(carcass)

    # 4 hinged shaker doors: door_l1, door_l2, door_r1, door_r2
    door_specs = [
        ("door_l1", -596, "-X-Y", "-Z"),
        ("door_l2", -324, "-X-Y", "Z"),
        ("door_r1", 324, "+X-Y", "-Z"),
        ("door_r2", 596, "+X-Y", "Z"),
    ]
    for dname, dx, janchor, jaxis in door_specs:
        panel = s3d.at(
            s3d.material(s3d.box(f"vanity_{dname}_panel", 268, 20, 670), *BIRCH),
            x=dx,
            y=-248,
            z=115,
        )
        knob = s3d.at(
            s3d.material(s3d.box(f"vanity_{dname}_knob", 18, 16, 48), *CHROME),
            x=dx + (90 if dname.endswith("1") else -90),
            y=-262,
            z=680,
        )
        grp = s3d.group(f"vanity_{dname}_grp", panel, knob)
        parts.append(s3d.joint(dname, grp, on=s3d.bbox(carcass, janchor), kind="revolute", axis=jaxis, range=(0, 100)))

    # 2 center sliding drawers: drawer_c1, drawer_c2
    for dr_name, dz in [("drawer_c1", 115), ("drawer_c2", 455)]:
        box_dr = s3d.at(s3d.material(s3d.box(f"vanity_{dr_name}_box", 290, 440, 280), *BIRCH), y=-10, z=dz)
        face_dr = s3d.at(s3d.material(s3d.box(f"vanity_{dr_name}_face", 300, 20, 300), *BIRCH), y=-248, z=dz)
        pull_dr = s3d.at(s3d.material(s3d.box(f"vanity_{dr_name}_pull", 110, 16, 18), *CHROME), y=-262, z=dz + 140)
        grp = s3d.group(f"vanity_{dr_name}_grp", box_dr, face_dr, pull_dr)
        parts.append(s3d.joint(dr_name, grp, on=s3d.bbox(carcass, "-Y"), kind="prismatic", axis="-Y", range=(0, 360)))

    # Marble counter (z=810..850) carved with two rectangular undermount ceramic bowls + backsplash (z=850..940)
    counter_outer = s3d.at(s3d.material(s3d.box("vanity_marble_counter", WIDTH, DEPTH, 40), *MARBLE), z=810)
    bowl_cut_l = s3d.at(s3d.box("bowl_cut_l", 420, 290, 50), x=-460, y=-20, z=805)
    bowl_cut_r = s3d.at(s3d.box("bowl_cut_r", 420, 290, 50), x=460, y=-20, z=805)
    counter = s3d.cut(counter_outer, bowl_cut_l, bowl_cut_r)
    backsplash = s3d.at(s3d.material(s3d.box("vanity_backsplash", WIDTH, 24, 90), *MARBLE), y=258, z=850)
    parts.extend([counter, backsplash])

    # Two undermount ceramic bowls & dual chrome faucets
    for side, bx in [("left", -460), ("right", 460)]:
        basin_outer = s3d.at(s3d.material(s3d.box(f"vanity_basin_{side}", 440, 310, 130), *CERAMIC), x=bx, y=-20, z=690)
        basin_cav = s3d.at(s3d.box(f"basin_cav_{side}", 400, 270, 110), x=bx, y=-20, z=710)
        basin = s3d.cut(basin_outer, basin_cav)
        faucet_post = s3d.at(s3d.material(s3d.box(f"vanity_faucet_{side}", 32, 32, 80), *CHROME), x=bx, y=180, z=850)
        faucet_spout = s3d.at(s3d.material(s3d.box(f"vanity_spout_{side}", 24, 90, 18), *CHROME), x=bx, y=145, z=906)
        parts.extend([basin, faucet_post, faucet_spout])

    return s3d.assembly("vanity_bath_double_1500", *parts)
