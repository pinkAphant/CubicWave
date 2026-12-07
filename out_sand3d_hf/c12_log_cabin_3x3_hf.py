"""c12_log_cabin_3x3_hf — coon-cute log cabin, 3000 x 3000 x 2900.

Every group is no_collider (full_waist).
"""
import sand3d as s3d

W, D, H = 3000, 3000, 2900
LOG_T = 540
WALL_H = LOG_T * 6 - 10

TRIM_D = 140
WINDOW_W = 1200
PIECE_META = {"no_collider": [f"cabin_trim_{ch}" for ch in ("top", "corner_l",
                                                            "corner_r", "panel_l", "panel_r")]}


def build():
    log_band = s3d.material(
        s3d.at(s3d.box("log_band", D, WALL_H + 60, LOG_T), z=0), wood="oak")
    for k in range(WALL_H, H - 1, LOG_T):
        band = s3d.material(s3d.at(s3d.box("band", D, WALL_H, LOG_T), z=k),
                           wood="pine")
        log_band = s3d.join(log_band, band)

    trim_top = s3d.material(
        s3d.at(s3d.box("cabin_trim_top", W, 20, TRIM_D), z=H - TRIM_D),
        color="#5e4b36")
    corner_l = s3d.material(
        s3d.at(s3d.box("corner_l", LOG_T, WALL_H, LOG_T), x=-W / 2, y=(D - LOG_T) / 2, z=0), wood="oak")
    panel_l = s3d.material(
        s3d.at(s3d.box("panel_l", LOG_T, D - 2 * LOG_T, WALL_H - 10),
               x=-W / 4, y=0, z=LOG_T + 5), color="#6b4e3c")

    corner_r = s3d.material(
        s3d.at(s3d.box("corner_r", LOG_T, WALL_H, LOG_T), x=W / 2, y=(D - LOG_T) / 2, z=0), wood="oak")
    panel_r = s3d.material(
        s3d.at(s3d.box("panel_r", LOG_T, D - 2 * LOG_T, WALL_H - 10),
               x=W / 4, y=0, z=LOG_T + 5), color="#6b4e3c")

    window_base = s3d.material(
        s3d.at(s3d.box("window_base", WINDOW_W, WALL_H - 80, TRIM_D),
               x=0, y=D / 2 - WINDOW_W / 2, z=WALL_H - 140),
        color="#5e4b36")
    glass = s3d.material(
        s3d.at(s3d.box("glass", WINDOW_W - 160, TRIM_D + 120, 120),
               x=0, y=D / 2 - WINDOW_W / 2, z=WALL_H - 80), color="#7abbd0", opacity=0.35)

    return s3d.group("cabin_group", log_band, trim_top, corner_l, panel_l,
                    corner_r, panel_r, window_base, glass)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/c12_log_cabin_3x3_hf.glb")
