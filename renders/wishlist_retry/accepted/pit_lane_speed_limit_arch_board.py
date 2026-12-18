"""pit_lane_speed_limit_arch_board — 2800x380x2640 mm pit-lane entry speed-limit gantry arch seated at z=0: aluminium truss arch mounting a painted_metal board with light 60 KPH LED digits (s3d.facets(8))."""
import sand3d as s3d

ALU = ("aluminium", "#c4ccd2")
BOARD = ("painted_metal", "#242628")
LED = ("light", "#ffaa28")

W, T, H = 2800, 380, 2640


def build():
    parts = []
    for sx in (-1, 1):
        parts.append(s3d.material(s3d.at(s3d.box(f"column_{sx}", 140, T, 2200), x=sx * 1330, z=0), *ALU))
    parts.append(s3d.material(s3d.at(s3d.box("truss_top", W, T, 120), z=2520), *ALU))
    parts.append(s3d.material(s3d.at(s3d.box("truss_bottom", 2520, T, 120), z=2200), *ALU))
    for i, bx in enumerate((-1080, -360, 360, 1080)):
        parts.append(s3d.material(s3d.at(s3d.box(f"truss_post_{i}", 60, 60, 200), x=bx, z=2320), *ALU))
    parts.append(s3d.material(s3d.at(s3d.box("sign_board", 1500, 60, 700), y=-170, z=1500), *BOARD))
    # 60 KPH LED digits: seven-segment bars built from boxes
    seg_w, seg_h = 120, 220
    for i, dx in enumerate((-420, -140, 140, 420)):
        for j, (sx, sz) in enumerate(((-seg_w / 2, 1850), (seg_w / 2, 1850), (-seg_w / 2, 1610), (seg_w / 2, 1610))):
            parts.append(s3d.material(s3d.at(s3d.box(f"digit_{i}_seg_{j}", 40, 30, seg_h), x=dx + sx, y=-205, z=sz), *LED))
    return s3d.assembly("pit_lane_speed_limit_arch_board", *parts)
