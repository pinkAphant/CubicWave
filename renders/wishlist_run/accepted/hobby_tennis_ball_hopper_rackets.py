"""Wire tennis ball hopper basket filled with neon-yellow tennis balls and two leaning rackets."""
import math
import sand3d as s3d

STEEL = ("steel", "#23262C")
NEON = ("foam", "#D8FF38")
RED = ("plastic", "#D42626")
BLUE = ("plastic", "#2A68C8")
WHITE = ("plastic", "#F4F4F0")


def build():
    parts = []
    # Wire basket base ring at z=0..12
    with s3d.facets(8):
        base_ring = s3d.at(
            s3d.material(s3d.tube("basket_base_ring", 320, 296, 12), *STEEL),
            z=0,
        )
        top_ring = s3d.at(
            s3d.material(s3d.tube("basket_top_ring", 320, 296, 12), *STEEL),
            z=260,
        )
        parts.extend([base_ring, top_ring])

    # 8 vertical wire struts
    for i in range(8):
        ang = math.radians(i * 45)
        sx = int(round(152 * math.cos(ang)))
        sy = int(round(152 * math.sin(ang)))
        strut = s3d.at(
            s3d.material(s3d.box(f"basket_strut_{i}", 10, 10, 260), *STEEL),
            x=sx,
            y=sy,
            z=0,
        )
        parts.append(strut)

    # 14 neon-yellow tennis balls inside basket (z=12..260)
    with s3d.facets(6):
        for i in range(14):
            layer = i // 7
            idx = i % 7
            ang = math.radians(idx * (360 / 7) + layer * 25)
            r_off = 0 if idx == 0 else 78
            bx = int(round(r_off * math.cos(ang)))
            by = int(round(r_off * math.sin(ang)))
            bz = 12 + layer * 72
            ball = s3d.at(
                s3d.material(s3d.sphere(f"tennis_ball_{i}", 72), *NEON),
                x=bx,
                y=by,
                z=bz,
            )
            parts.append(ball)

    # Two leaning rackets (head at z=820)
    for r_i, (mat, rx, ry, rz) in enumerate([(RED, -110, -40, -14), (BLUE, 110, 40, 14)]):
        handle = s3d.at(
            s3d.material(s3d.box(f"racket_handle_{r_i}", 24, 24, 220), *mat),
            x=rx,
            y=ry,
            z=120,
            ry=rz,
        )
        head = s3d.at(
            s3d.material(s3d.box(f"racket_head_{r_i}", 160, 20, 220), *mat),
            x=rx + 40,
            y=ry,
            z=600,
            ry=rz,
        )
        parts.extend([handle, head])

    return s3d.assembly("hobby_tennis_ball_hopper_rackets", *parts)
