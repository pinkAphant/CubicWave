"""16-inch acoustic floor tom drum on 3 chrome legs."""
import math
import sand3d as s3d

SHELL_DIA = 410
SHELL_H = 400
HOOP_DIA = 426
HOOP_H = 16
HEAD_DIA = 404
HEAD_H = 14
TOTAL_H = 620
LEG_RADIUS = 266
FOOT_DIA = 28
FOOT_H = 18

RUBY = ("glossy_plastic", "#B8292F")
CREAM = ("plastic", "#F2EFE6")
CHROME = ("chrome", "#D5DAE0")
RUBBER = ("rubber", "#23262A")


def build():
    z_bot_head = TOTAL_H - SHELL_H - HEAD_H - 12  # 194
    z_shell = z_bot_head + HEAD_H  # 208
    z_top_head = z_shell + SHELL_H  # 608 -> Wait: 608 + 12 = 620

    parts = []
    with s3d.facets(16):
        shell = s3d.at(
            s3d.material(s3d.cylinder("tom_shell", SHELL_DIA, SHELL_H), *RUBY),
            z=z_shell,
        )
        bot_head = s3d.at(
            s3d.material(s3d.cylinder("bottom_drumhead", HEAD_DIA, HEAD_H), *CREAM),
            z=z_bot_head,
        )
        top_head = s3d.at(
            s3d.material(s3d.cylinder("top_drumhead", HEAD_DIA, 12), *CREAM),
            z=z_top_head,
        )
        bot_hoop = s3d.at(
            s3d.material(s3d.cylinder("bottom_tension_hoop", HOOP_DIA, HOOP_H), *CHROME),
            z=z_bot_head + 4,
        )
        top_hoop = s3d.at(
            s3d.material(s3d.cylinder("top_tension_hoop", HOOP_DIA, HOOP_H), *CHROME),
            z=z_top_head - 8,
        )
        parts.extend([shell, bot_head, top_head, bot_hoop, top_hoop])

    with s3d.facets(4):
        for i, deg in enumerate((45, 165, 285)):
            rad = math.radians(deg)
            lx = round(LEG_RADIUS * math.cos(rad))
            ly = round(LEG_RADIUS * math.sin(rad))
            bx = round((SHELL_DIA * 0.5 + 28) * math.cos(rad))
            by = round((SHELL_DIA * 0.5 + 28) * math.sin(rad))

            foot = s3d.at(
                s3d.material(s3d.cylinder(f"rubber_foot_{i}", FOOT_DIA, FOOT_H), *RUBBER),
                x=lx,
                y=ly,
                z=0,
            )
            leg = s3d.at(
                s3d.material(s3d.cylinder(f"chrome_leg_{i}", 14, 270), *CHROME),
                x=lx,
                y=ly,
                z=FOOT_H,
            )
            bracket = s3d.at(
                s3d.material(s3d.box(f"leg_bracket_{i}", 74, 24, 28), *CHROME),
                x=bx,
                y=by,
                z=256,
                rz=deg,
            )
            parts.extend([foot, leg, bracket])

    return s3d.assembly("inst_drum_floor_tom", *parts)
