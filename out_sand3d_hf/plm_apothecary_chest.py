"""Dark walnut and plum-enamel apothecary cabinet with an articulated sliding drawer and hinged glass door."""
import sand3d as s3d

WALNUT = ("walnut", "#462A22")
PLUM = ("painted_metal", "#542146")
BRASS = ("brass", "#D5A952")
GLASS = ("glass", "#D7ECF2")
AMETHYST = ("glass", "#8B4E8A")

CAB_W = 540
CAB_D = 340
LEG_H = 120
LOWER_H = 220
UPPER_H = 440
WALL_T = 22


def build():
    parts = []
    # Four corner legs seated at z=0
    with s3d.facets(8):
        for i, (lx, ly) in enumerate([
            (-CAB_W // 2 + 34, -CAB_D // 2 + 34),
            (CAB_W // 2 - 34, -CAB_D // 2 + 34),
            (-CAB_W // 2 + 34, CAB_D // 2 - 34),
            (CAB_W // 2 - 34, CAB_D // 2 - 34),
        ]):
            leg = s3d.at(s3d.material(s3d.cylinder(f"cab_leg_{i}", 42, LEG_H), *WALNUT), x=lx, y=ly, z=0)
            parts.append(leg)

    # Lower drawer carcass with front cavity for sliding drawer
    lower_raw = s3d.box("lower_carcass", CAB_W, CAB_D, LOWER_H)
    drawer_cavity = s3d.at(
        s3d.box("drawer_cavity_cut", CAB_W - 2 * WALL_T, CAB_D - WALL_T, LOWER_H - 2 * WALL_T),
        x=0, y=-WALL_T // 2, z=WALL_T
    )
    lower_carcass = s3d.at(s3d.material(s3d.cut(lower_raw, drawer_cavity), *WALNUT), z=LEG_H)
    parts.append(lower_carcass)

    # Articulated prismatic sliding drawer
    drawer_w = CAB_W - 2 * WALL_T - 12
    drawer_d = CAB_D - WALL_T - 16
    drawer_h = LOWER_H - 2 * WALL_T - 12
    drawer_box_raw = s3d.box("drawer_box", drawer_w, drawer_d, drawer_h)
    drawer_box = s3d.at(
        s3d.material(s3d.shell(drawer_box_raw, 14, open="+Z"), *WALNUT),
        x=0, y=-6, z=LEG_H + WALL_T + 6
    )
    drawer_front = s3d.at(
        s3d.material(s3d.box("drawer_plum_front", drawer_w + 10, 20, drawer_h + 6), *PLUM),
        x=0, y=-CAB_D // 2 + 4, z=LEG_H + WALL_T + 3
    )
    with s3d.facets(10):
        drawer_knob_l = s3d.at(
            s3d.at(s3d.material(s3d.cylinder("drawer_knob_0", 24, 22), *BRASS), rx=90),
            x=-110, y=-CAB_D // 2 - 4, z=LEG_H + LOWER_H // 2 - 12
        )
        drawer_knob_r = s3d.at(
            s3d.at(s3d.material(s3d.cylinder("drawer_knob_1", 24, 22), *BRASS), rx=90),
            x=110, y=-CAB_D // 2 - 4, z=LEG_H + LOWER_H // 2 - 12
        )
    drawer_grp = s3d.group("apothecary_drawer", drawer_box, drawer_front, drawer_knob_l, drawer_knob_r)
    parts.append(s3d.joint("drawer_slide", drawer_grp, on=s3d.bbox(lower_carcass, "-Y"), kind="prismatic", axis="Y", range=(-200, 0)))

    # Upper cabinet carcass with carved interior & central shelf
    upper_z = LEG_H + LOWER_H
    upper_raw = s3d.box("upper_carcass", CAB_W, CAB_D, UPPER_H)
    upper_cavity = s3d.at(
        s3d.box("upper_cavity_cut", CAB_W - 2 * WALL_T, CAB_D - WALL_T, UPPER_H - 2 * WALL_T),
        x=0, y=-WALL_T // 2, z=WALL_T
    )
    upper_carcass = s3d.at(s3d.material(s3d.cut(upper_raw, upper_cavity), *WALNUT), z=upper_z)
    parts.append(upper_carcass)

    mid_shelf = s3d.at(
        s3d.material(s3d.box("interior_shelf", CAB_W - 2 * WALL_T, CAB_D - WALL_T - 12, 18), *WALNUT),
        x=0, y=4, z=upper_z + UPPER_H // 2 - 9
    )
    parts.append(mid_shelf)

    # Interior apothecary bottles
    with s3d.facets(10):
        for idx, (bx, bz, bh) in enumerate([
            (-140, upper_z + WALL_T, 130),
            (-40, upper_z + WALL_T, 110),
            (70, upper_z + WALL_T, 140),
            (-100, upper_z + UPPER_H // 2 + 9, 120),
            (30, upper_z + UPPER_H // 2 + 9, 100),
        ]):
            bottle = s3d.at(s3d.material(s3d.cylinder(f"elixir_bottle_{idx}", 56, bh), *AMETHYST), x=bx, y=20, z=bz)
            stopper = s3d.at(s3d.material(s3d.cylinder(f"bottle_stopper_{idx}", 24, 22), *BRASS), x=bx, y=20, z=bz + bh)
            parts.extend([bottle, stopper])

    # Articulated hinged glass door on left edge (-X)
    door_w = CAB_W - 2 * WALL_T - 8
    door_h = UPPER_H - 2 * WALL_T - 8
    frame_raw = s3d.box("door_frame_outer", door_w, 20, door_h)
    frame_hole = s3d.at(s3d.box("door_frame_cut", door_w - 64, 24, door_h - 64), z=32)
    door_frame = s3d.at(s3d.material(s3d.cut(frame_raw, frame_hole), *PLUM), x=0, y=-CAB_D // 2 + 12, z=upper_z + WALL_T + 4)
    door_glass = s3d.at(
        s3d.material(s3d.box("door_glass_pane", door_w - 64, 8, door_h - 64), *GLASS),
        x=0, y=-CAB_D // 2 + 12, z=upper_z + WALL_T + 36
    )
    with s3d.facets(10):
        door_latch = s3d.at(
            s3d.at(s3d.material(s3d.cylinder("door_brass_latch", 24, 20), *BRASS), rx=90),
            x=door_w // 2 - 20, y=-CAB_D // 2 + 4, z=upper_z + UPPER_H // 2 - 12
        )
    door_grp = s3d.group("apothecary_door", door_frame, door_glass, door_latch)
    parts.append(s3d.joint("door_hinge", door_grp, on=s3d.bbox(upper_carcass, "-X-Y"), kind="revolute", axis="Z", range=(-110, 0)))

    # Crown cornice
    cornice = s3d.at(s3d.material(s3d.box("crown_cornice", CAB_W + 28, CAB_D + 24, 34), *WALNUT), z=upper_z + UPPER_H)
    parts.append(cornice)

    return s3d.assembly("plm_apothecary_chest", *parts)
