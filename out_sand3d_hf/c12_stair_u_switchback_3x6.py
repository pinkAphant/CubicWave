"""C12 3000x6000x3000 mm commercial concrete U-switchback stairwell at z=0."""
import sand3d as s3d

CONCRETE = ("concrete", "#90918d")
NOSING = ("painted_metal", "#e5ba24")
STEEL = ("steel", "#8c939b")


def _sloped_rail(name, x_pos, y0, z0, y1, z1):
    pts = [(-z0, y0), (-z1, y1), (-z1 - 40, y1), (-z0 - 40, y0)]
    return s3d.at(s3d.material(s3d.extrude(name, s3d.poly(pts), 40), *STEEL), x=x_pos - 20, ry=90)


def build():
    parts = []
    # Perimeter threshold base frame (3000 x 6000)
    parts.append(s3d.at(s3d.material(s3d.box("thresh_f", 3000, 220, 40), *CONCRETE), y=-2890, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("thresh_b", 3000, 220, 40), *CONCRETE), y=2890, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("thresh_l", 220, 5560, 40), *CONCRETE), x=-1390, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("thresh_r", 220, 5560, 40), *CONCRETE), x=1390, z=0))

    # Mid-landing (2650 x 1400 at z=1320..1500, y=+1500..+2900)
    landing = s3d.at(s3d.material(s3d.box("mid_landing", 2650, 1400, 180), *CONCRETE), y=2200, z=1320)
    parts.append(landing)
    for sx in (-1, 1):
        for sy in (1600, 2740):
            parts.append(
                s3d.at(
                    s3d.material(s3d.box(f"landing_col_{sx}_{sy}", 160, 160, 1280), *CONCRETE),
                    x=sx * 1240,
                    y=sy,
                    z=40,
                )
            )

    # Lower flight (x=-725, 8 treads climbing +Y from y=-2760 to y=1500, z=1500)
    for i in range(8):
        ty = -2480 + i * 560
        tz = i * 187
        step = s3d.at(s3d.material(s3d.box(f"lower_step_{i}", 1250, 580, 188), *CONCRETE), x=-725, y=ty, z=tz)
        nos = s3d.at(s3d.material(s3d.box(f"lower_nosing_{i}", 1230, 40, 20), *NOSING), x=-725, y=ty - 275, z=tz + 174)
        parts.extend([step, nos])

    # Upper flight (x=+725, 8 treads climbing -Y to z=3000)
    for i in range(8):
        ty = 1360 - i * 560
        tz = 1500 + i * 186
        step = s3d.at(s3d.material(s3d.box(f"upper_step_{i}", 1250, 580, 188), *CONCRETE), x=725, y=ty, z=tz)
        nos = s3d.at(s3d.material(s3d.box(f"upper_nosing_{i}", 1230, 40, 20), *NOSING), x=725, y=ty + 275, z=tz + 174)
        parts.extend([step, nos])

    # Galvanized steel tubular handrails
    for hx in (-80, 80):
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_post_f_{hx}", 40, 40, 2860), *STEEL), x=hx, y=-2820, z=40))
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_post_b_{hx}", 40, 40, 2400), *STEEL), x=hx, y=1500, z=0))
    parts.append(_sloped_rail("lower_handrail", -80, -2820, 960, 1500, 2360))
    parts.append(_sloped_rail("upper_handrail", 80, 1500, 2360, -2820, 2900))

    return s3d.assembly("c12_stair_u_switchback_3x6", *parts)
