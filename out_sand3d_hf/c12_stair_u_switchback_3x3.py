"""C12 3000x3000x3000 mm compact U-switchback residential staircase at z=0."""
import sand3d as s3d

OAK = ("oak", "#bc8d56")
STEEL = ("steel", "#32373d")


def _sloped_rail(name, x_pos, y0, z0, y1, z1):
    pts = [(-z0, y0), (-z1, y1), (-z1 - 40, y1), (-z0 - 40, y0)]
    return s3d.at(s3d.material(s3d.extrude(name, s3d.poly(pts), 48), *STEEL), x=x_pos - 24, ry=90)


def build():
    parts = []
    # Perimeter steel floor base frame (3000 x 3000)
    parts.append(s3d.at(s3d.material(s3d.box("base_curb_f", 3000, 100, 30), *STEEL), y=-1450, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("base_curb_b", 3000, 100, 30), *STEEL), y=1450, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("base_curb_l", 100, 2800, 30), *STEEL), x=-1450, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("base_curb_r", 100, 2800, 30), *STEEL), x=1450, z=0))

    # Mid-landing at z=1240..1400 (2300 x 960 mm, y=+540..+1500) supported by 4 steel posts
    landing = s3d.at(s3d.material(s3d.box("mid_landing", 2300, 960, 160), *OAK), y=1020, z=1240)
    parts.append(landing)
    for sx in (-1, 1):
        for sy in (580, 1340):
            parts.append(
                s3d.at(
                    s3d.material(s3d.box(f"landing_post_{sx}_{sy}", 100, 100, 1240), *STEEL),
                    x=sx * 1080,
                    y=sy,
                    z=0,
                )
            )

    # Lower flight: 7 separate oak treads climbing +Y on -X side (x=-625, z=200..1400)
    for i in range(7):
        ty = -1200 + i * 240
        tz = 140 + i * 200
        sw = 120 - (i % 2) * 8
        tread = s3d.at(s3d.material(s3d.box(f"lower_tread_{i}", 1050, 260, 60), *OAK), x=-625, y=ty, z=tz)
        sd = 420 if i == 0 else (480 if i == 6 else 320)
        sy_off = -70 if i == 0 else (100 if i == 6 else 0)
        stringer = s3d.at(s3d.material(s3d.box(f"lower_stringer_{i}", sw, sd, 210), *STEEL), x=-625, y=ty + sy_off, z=max(4, tz - 180))
        parts.extend([tread, stringer])

    # Upper flight: 8 separate oak treads climbing -Y on +X side (x=+625, z=1600..3000)
    for i in range(8):
        ty = 480 - i * 240
        tz = 1540 + i * 200
        sw = 120 - (i % 2) * 8
        tread = s3d.at(s3d.material(s3d.box(f"upper_tread_{i}", 1050, 260, 60), *OAK), x=625, y=ty, z=tz)
        stringer = s3d.at(s3d.material(s3d.box(f"upper_stringer_{i}", sw, 320, 210), *STEEL), x=625, y=ty, z=tz - 180)
        parts.extend([tread, stringer])

    # Matte-black steel switchback handrails along center well (resting on base_curb_f at z=30)
    for hx in (-80, 80):
        parts.append(s3d.at(s3d.material(s3d.box(f"well_post_f_{hx}", 40, 40, 2870), *STEEL), x=hx, y=-1420, z=30))
        parts.append(s3d.at(s3d.material(s3d.box(f"well_post_b_{hx}", 40, 40, 2300), *STEEL), x=hx, y=540, z=0))
    parts.append(_sloped_rail("lower_handrail", -80, -1420, 960, 540, 2260))
    parts.append(_sloped_rail("upper_handrail", 80, 540, 2260, -1420, 2900))

    return s3d.assembly("c12_stair_u_switchback_3x3", *parts)
