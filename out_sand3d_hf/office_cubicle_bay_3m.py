"""C12 3 m L-shaped office cubicle workstation bay with file pedestal and overhead hutch."""
import sand3d as s3d

FABRIC = ("fabric", "#8A929A")
ALUM = ("aluminium", "#6E767E")
BIRCH = ("birch", "#DAC29A")
STEEL = ("steel", "#586068")
DARK = ("plastic", "#22252A")

WIDTH = 3000
DEPTH = 1600
HEIGHT = 1560


def build():
    parts = []
    # 3-sided modular acoustic partition walls (z=0..1530 under trim)
    wall_back = s3d.at(s3d.material(s3d.box("cubicle_wall_back", WIDTH, 80, HEIGHT - 30), *FABRIC), y=DEPTH // 2 - 40, z=0)
    wall_left = s3d.at(s3d.material(s3d.box("cubicle_wall_left", 80, DEPTH - 80, HEIGHT), *FABRIC), x=-(WIDTH // 2 - 40), y=-40, z=0)
    wall_right = s3d.at(s3d.material(s3d.box("cubicle_wall_right", 80, DEPTH - 80, HEIGHT), *FABRIC), x=WIDTH // 2 - 40, y=-40, z=0)
    # Aluminium top trim caps (inset 4 mm from outer wall planes)
    cap_back = s3d.at(s3d.material(s3d.box("cubicle_trim_back", WIDTH - 16, 84, 30), *ALUM), y=DEPTH // 2 - 40, z=HEIGHT - 30)
    parts.extend([wall_back, wall_left, wall_right, cap_back])

    # Wrap-around birch L-desktop at z=720..760
    desk_main = s3d.at(s3d.material(s3d.box("cubicle_desk_main", WIDTH - 160, 720, 40), *BIRCH), y=360, z=720)
    desk_return = s3d.at(s3d.material(s3d.box("cubicle_desk_return", 720, 800, 40), *BIRCH), x=-1060, y=-400, z=720)
    grommet = s3d.at(s3d.material(s3d.box("cubicle_cable_grommet", 90, 90, 12), *DARK), x=200, y=540, z=754)
    parts.extend([desk_main, desk_return, grommet])

    # Under-desk grey steel file pedestal (z=0..720) with sliding drawer via pedestal_drawer
    ped_outer = s3d.at(s3d.material(s3d.box("cubicle_file_pedestal", 460, 620, 720), *STEEL), x=1160, y=380, z=0)
    ped_cav = s3d.at(s3d.box("pedestal_drawer_cav", 410, 560, 320), x=1160, y=340, z=340)
    pedestal = s3d.cut(ped_outer, ped_cav)
    parts.append(pedestal)

    dr_box = s3d.at(s3d.material(s3d.box("pedestal_dr_box", 396, 540, 290), *STEEL), x=1160, y=350, z=350)
    dr_face = s3d.at(s3d.material(s3d.box("pedestal_dr_face", 410, 20, 310), *STEEL), x=1160, y=68, z=344)
    dr_pull = s3d.at(s3d.material(s3d.box("pedestal_dr_pull", 140, 16, 18), *ALUM), x=1160, y=54, z=600)
    dr_grp = s3d.group("pedestal_drawer_grp", dr_box, dr_face, dr_pull)
    parts.append(s3d.joint("pedestal_drawer", dr_grp, on=s3d.bbox(pedestal, "-Y"), kind="prismatic", axis="-Y", range=(0, 340)))

    # Wall-hung overhead steel binder hutch (z=1160..1520) with upward-flipping door via overhead_bin_flap
    hutch_outer = s3d.at(s3d.material(s3d.box("cubicle_overhead_hutch", 1400, 360, 360), *STEEL), y=540, z=1160)
    hutch_cav = s3d.at(s3d.box("hutch_cavity", 1340, 320, 300), y=510, z=1190)
    hutch = s3d.cut(hutch_outer, hutch_cav)
    parts.append(hutch)

    flap_door = s3d.at(s3d.material(s3d.box("hutch_flap_door", 1340, 20, 300), *ALUM), y=356, z=1190)
    flap_pull = s3d.at(s3d.material(s3d.box("hutch_flap_pull", 200, 16, 18), *DARK), y=342, z=1220)
    flap_grp = s3d.group("overhead_flap_grp", flap_door, flap_pull)
    parts.append(s3d.joint("overhead_bin_flap", flap_grp, on=s3d.bbox(hutch, "-Y+Z"), kind="revolute", axis="X", range=(0, 95)))

    return s3d.assembly("office_cubicle_bay_3m", *parts)
