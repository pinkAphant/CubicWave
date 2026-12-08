"""Stepped sandstone ghat stairs lined with 25 glowing oil diyas."""
import sand3d as s3d

STONE = ("concrete", "#C8B99E")
DIYA = ("ceramic", "#9C4A2D")
FLAME = ("light", "#FFAA2B")


def build():
    parts = []
    # 5-step stone ghat stair (1400 x 1100 x 900)
    for i in range(5):
        step_h = 180 * (i + 1)
        step_y = -440 + i * 220
        parts.append(s3d.at(s3d.material(s3d.box(f"ghat_step_{i}", 1400, 220, step_h), *STONE), y=step_y, z=0))

    # 25 glowing clay diyas seated on the 5 steps (5 per step)
    for i in range(5):
        step_h = 180 * (i + 1)
        step_y = -440 + i * 220
        for j in range(5):
            dx = -560 + j * 280
            parts.append(s3d.at(s3d.material(s3d.box(f"diya_{i}_{j}", 64, 64, 36), *DIYA), x=dx, y=step_y, z=step_h))
            parts.append(s3d.at(s3d.material(s3d.box(f"flame_{i}_{j}", 24, 24, 44), *FLAME), x=dx, y=step_y, z=step_h + 36))

    return s3d.assembly("wf_diwali_ghat_candle_stairs", *parts)
