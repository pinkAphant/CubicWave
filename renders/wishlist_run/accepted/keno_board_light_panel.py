"""Lounge wall steel Keno number board seated at z=0 with glowing grid cells."""
import sand3d as s3d

STEEL = ("steel", "#24282E")
LIGHT = ("light", "#FFAA2B")
TRIM = ("chrome", "#D0D6DC")


def build():
    parts = []
    # Wall-mounted steel backplate seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("keno_backplate", 680, 24, 420), *STEEL), y=30, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("keno_top_trim", 680, 90, 24), *TRIM), y=-15, z=396))
    parts.append(s3d.at(s3d.material(s3d.box("keno_bot_trim", 680, 90, 24), *TRIM), y=-15, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("keno_l_trim", 24, 90, 372), *TRIM), x=-328, y=-15, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("keno_r_trim", 24, 90, 372), *TRIM), x=328, y=-15, z=24))
    # 4x3 grid of glowing amber number cells
    for r in range(3):
        for c in range(4):
            cx = -225 + c * 150
            cz = 60 + r * 110
            parts.append(s3d.at(s3d.material(s3d.box(f"keno_cell_{r}_{c}", 110, 20, 76), *LIGHT), x=cx, y=-12, z=cz))
    return s3d.assembly("keno_board_light_panel", *parts)
