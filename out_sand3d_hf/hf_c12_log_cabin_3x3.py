"""hf_c12_log_cabin_3x3 — Snap-kit log cabin, 3000 x 3000 footprint, 4-fold symmetric under 90 degree rotation about z.

Floor slab 3000 x 3000 x 150 at z=0. Four walls of stacked horizontal log cylinders (d=250) resting directly on the slab,
8 courses stacked at z=150 step 250, each wall length 3000 along its edge, corner logs overlap at corners. Gabled roof:
two sloped planks 3300 x 1700 x 100 meeting at ridge, resting directly on the top log course. All parts touching, no gaps.

Corner logic: each corner log spans two walls and sits at z = 2175 (top of the 8th course + slab).
The corner log's base is at z = 1925 so its top aligns with the top course at z = 2175.
For overlapping wall logs, the first log starts at z = 1775 and every subsequent log is offset by 250 mm in +Z.
"""
import sand3d as s3d

SLAB = ("oak", "#DCE2DD")
LOG = ("oak", "#9A6B4D")
ROOF = ("painted_metal", "#D85A2A")


def build():
    floor = s3d.material(s3d.box("floor", 3000, 3000, 150), *SLAB)
    s3d.at(floor, z=0)

    # Wall log parameters
    D_LOG = 250
    STEP = 250
    COURSES = 8
    WALL_H = COURSES * STEP  # 2000 mm
    SLAB_H = 150
    TOP_Z = SLAB_H + (COURSES - 1) * STEP  # 1925 mm

    # Four walls, each a stack of log cylinders
    wall_x = []
    for z in range(SLAB_H, TOP_Z, STEP):
        wall_x.append(s3d.material(s3d.at(s3d.cylinder("log_x", D_LOG, z - SLAB_H), x=1375, y=-100, z=z), *LOG))
    wall_y = []
    for z in range(SLAB_H, TOP_Z, STEP):
        wall_y.append(s3d.material(s3d.at(s3d.cylinder("log_y", D_LOG, z - SLAB_H), x=125, y=-1375, z=z), *LOG))
    wall_neg_x = []
    for z in range(SLAB_H, TOP_Z, STEP):
        wall_neg_x.append(s3d.material(s3d.at(s3d.cylinder("log_neg_x", D_LOG, z - SLAB_H), x=-1375, y=100, z=z), *LOG))
    wall_neg_y = []
    for z in range(SLAB_H, TOP_Z, STEP):
        wall_neg_y.append(s3d.material(s3d.at(s3d.cylinder("log_neg_y", D_LOG, z - SLAB_H), x=125, y=1375, z=z), *LOG))

    walls = wall_x + wall_y + wall_neg_x + wall_neg_y
    body = walls
    body = s3d.material(body, *SLAB)  # exterior wood color for the cabin shell

    # Corner logs: each corner log spans two walls and sits at z = 1925 (top of the 8th course + slab)
    # The corner log's base is at z = 1775 so its top aligns with the top course at z = 1925
    corner_log_z = TOP_Z - STEP
    corner_logs = [
        s3d.material(s3d.at(s3d.cylinder("corner_log", D_LOG, corner_log_z), x=1375, y=-100, z=corner_log_z), *LOG),  # +X wall corner
        s3d.material(s3d.at(s3d.cylinder("corner_log", D_LOG, corner_log_z), x=125, y=-1375, z=corner_log_z), *LOG),   # -Y wall corner
        s3d.material(s3d.at(s3d.cylinder("corner_log", D_LOG, corner_log_z), x=-1375, y=100, z=corner_log_z), *LOG),  # -X wall corner
        s3d.material(s3d.at(s3d.cylinder("corner_log", D_LOG, corner_log_z), x=125, y=1375, z=corner_log_z), *LOG),   # +Y wall corner
    ]
    corners = corner_logs
    body = s3d.join(body, corners)

    # Gabled roof: two sloped planks 3300 x 1700 x 100 meeting at ridge
    PLANK_H = 100
    SLAB_H = 150
    WALL_TOP_Z = SLAB_H + (COURSES - 1) * SLAB_H  # 2000 mm
    RISE = 1700
    RUN = 3300
    SLAB_H = 150
    WALL_TOP_Z
