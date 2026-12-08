"""Combined painted_metal rolling tray seated at z=0 with integrated corner ceramic notched ashtray well."""
import sand3d as s3d

TRAY_W = 290
TRAY_D = 210
TRAY_H = 24
WALL_T = 10
FLOOR_T = 10

SLATE = ("painted_metal", "#38444C")
TERRA = ("ceramic", "#D86A38")


def build():
    # Main tray floor + perimeter walls (open top)
    floor = s3d.at(s3d.material(s3d.box("tray_floor", TRAY_W, TRAY_D, FLOOR_T), *SLATE), z=0)
    wall_l = s3d.at(s3d.material(s3d.box("tray_wall_l", WALL_T, TRAY_D, TRAY_H - FLOOR_T), *SLATE), x=-TRAY_W // 2 + WALL_T // 2, z=FLOOR_T)
    wall_r = s3d.at(s3d.material(s3d.box("tray_wall_r", WALL_T, TRAY_D, TRAY_H - FLOOR_T), *SLATE), x=TRAY_W // 2 - WALL_T // 2, z=FLOOR_T)
    wall_f = s3d.at(s3d.material(s3d.box("tray_wall_f", TRAY_W - 2 * WALL_T, WALL_T, TRAY_H - FLOOR_T), *SLATE), y=-TRAY_D // 2 + WALL_T // 2, z=FLOOR_T)
    wall_b = s3d.at(s3d.material(s3d.box("tray_wall_b", TRAY_W - 2 * WALL_T, WALL_T, TRAY_H - FLOOR_T), *SLATE), y=TRAY_D // 2 - WALL_T // 2, z=FLOOR_T)

    # Integrated corner ceramic notched ashtray well seated on tray floor
    ash_base = s3d.at(s3d.material(s3d.box("ashtray_well", 96, 96, 18), *TERRA), x=TRAY_W // 2 - WALL_T - 48, y=TRAY_D // 2 - WALL_T - 48, z=FLOOR_T)
    ash_notch = s3d.at(s3d.box("ashtray_notch", 44, 24, 14), x=TRAY_W // 2 - WALL_T - 48, y=TRAY_D // 2 - WALL_T - 90, z=FLOOR_T + 6)
    ashtray = s3d.cut(ash_base, ash_notch)

    return s3d.assembly("rolling_tray_ashtray_combo", floor, wall_l, wall_r, wall_f, wall_b, ashtray)
