"""Audio-reactive `plastic` (#1e2026) spectrum analyzer wall panel seated at z=0 with stepped `light` (#34e860) and `light` (#ff4238) EQ bars."""
import sand3d as s3d

WIDTH = 680
DEPTH = 64
HEIGHT = 340
BACK_T = 24
FRAME_W = 24
FRAME_H = 24
BAR_W = 44
BAR_GAP = 24
BAR_COUNT = 8
BAR_H = [120, 168, 216, 264, 288, 240, 192, 144]

DARK = ("plastic", "#1e2026")
GREEN = ("light", "#34e860")
RED = ("light", "#ff4238")


def build():
    back = s3d.material(s3d.box("analyzer_back_panel", WIDTH, BACK_T, HEIGHT), *DARK)
    back = s3d.at(back, y=DEPTH // 2 - BACK_T // 2, z=0)

    frame_bot = s3d.material(s3d.box("analyzer_frame_bottom", WIDTH, DEPTH, FRAME_H), *DARK)
    frame_bot = s3d.at(frame_bot, z=0)
    frame_top = s3d.material(s3d.box("analyzer_frame_top", WIDTH, DEPTH, FRAME_H), *DARK)
    frame_top = s3d.at(frame_top, z=HEIGHT - FRAME_H)
    frame_l = s3d.material(s3d.box("analyzer_frame_left", FRAME_W, DEPTH, HEIGHT - 2 * FRAME_H), *DARK)
    frame_l = s3d.at(frame_l, x=-(WIDTH // 2 - FRAME_W // 2), z=FRAME_H)
    frame_r = s3d.material(s3d.box("analyzer_frame_right", FRAME_W, DEPTH, HEIGHT - 2 * FRAME_H), *DARK)
    frame_r = s3d.at(frame_r, x=WIDTH // 2 - FRAME_W // 2, z=FRAME_H)

    bars = []
    total_w = BAR_COUNT * BAR_W + (BAR_COUNT - 1) * BAR_GAP
    x0 = -total_w // 2 + BAR_W // 2
    for i in range(BAR_COUNT):
        h = BAR_H[i]
        mat = RED if i >= BAR_COUNT - 2 else GREEN
        bar = s3d.material(s3d.box(f"eq_bar_{i}", BAR_W, 28, h), *mat)
        bar = s3d.at(bar, x=x0 + i * (BAR_W + BAR_GAP), y=-10, z=FRAME_H)
        bars.append(bar)

    return s3d.assembly("fx_eq_spectrum_panel", back, frame_bot, frame_top, frame_l, frame_r, *bars)
