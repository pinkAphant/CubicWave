"""Paired 10-inch and 12-inch ruby rack toms on a double tripod stand."""
import math
import sand3d as s3d

RUBY = ("glossy_plastic", "#B8292F")
WHITE = ("plastic", "#F3F2EE")
CHROME = ("chrome", "#D4D9DF")
RUBBER = ("rubber", "#23262A")


def _make_tom(name_prefix, dia, height, cx, cy, cz):
    parts = []
    with s3d.facets(12):
        shell = s3d.at(
            s3d.material(s3d.cylinder(f"{name_prefix}_shell", dia, height), *RUBY),
            x=cx,
            y=cy,
            z=cz,
        )
        top_head = s3d.at(
            s3d.material(s3d.cylinder(f"{name_prefix}_top_head", dia - 8, 12), *WHITE),
            x=cx,
            y=cy,
            z=cz + height - 2,
        )
        bot_head = s3d.at(
            s3d.material(s3d.cylinder(f"{name_prefix}_bot_head", dia - 8, 12), *WHITE),
            x=cx,
            y=cy,
            z=cz - 10,
        )
        top_hoop = s3d.at(
            s3d.material(s3d.cylinder(f"{name_prefix}_top_hoop", dia + 14, 14), *CHROME),
            x=cx,
            y=cy,
            z=cz + height - 10,
        )
        bot_hoop = s3d.at(
            s3d.material(s3d.cylinder(f"{name_prefix}_bot_hoop", dia + 14, 14), *CHROME),
            x=cx,
            y=cy,
            z=cz - 4,
        )
        parts.extend([shell, top_head, bot_head, top_hoop, bot_hoop])
    return parts


def build():
    parts = []

    with s3d.facets(6):
        center_post = s3d.at(
            s3d.material(s3d.cylinder("stand_center_post", 28, 700), *CHROME),
            x=0,
            y=40,
            z=120,
        )
        collar = s3d.at(
            s3d.material(s3d.cylinder("stand_collar_clamp", 44, 52), *CHROME),
            x=0,
            y=40,
            z=760,
        )
        parts.extend([center_post, collar])

        for i, deg in enumerate((90, 210, 330)):
            rad = math.radians(deg)
            fx = round(245 * math.cos(rad))
            fy = 40 + round(245 * math.sin(rad))
            foot = s3d.at(
                s3d.material(s3d.cylinder(f"tripod_foot_{i}", 30, 18), *RUBBER),
                x=fx,
                y=fy,
                z=0,
            )
            leg = s3d.material(
                s3d.loft(
                    f"tripod_leg_{i}",
                    s3d.at(s3d.circle(16), x=fx, y=fy, z=14),
                    s3d.at(s3d.circle(16), x=0, y=40, z=150 + i * 5),
                ),
                *CHROME,
            )
            parts.extend([foot, leg])

        # Twin L-rod arms connecting collar to tom shells
        for side, tx, tz, sz in (("left", -182, 870, 780), ("right", 160, 860, 788)):
            arm = s3d.material(
                s3d.loft(
                    f"tom_arm_{side}",
                    s3d.at(s3d.circle(16), x=0, y=40, z=sz),
                    s3d.at(s3d.circle(16), x=tx, y=-20, z=tz),
                ),
                *CHROME,
            )
            parts.append(arm)

    # 10-inch tom (260mm dia x 210mm) on left, 12-inch tom (310mm dia x 240mm) on right
    parts.extend(_make_tom("tom_10", 260, 210, -182, -20, 820))
    parts.extend(_make_tom("tom_12", 310, 240, 160, -20, 790))

    return s3d.assembly("inst_drum_rack_tom_pair", *parts)
