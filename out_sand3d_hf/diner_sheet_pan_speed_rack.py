"""Rolling commercial aluminium 10-tier bakery sheet-pan speed rack with 7 sheet pans."""
import sand3d as s3d

ALUM = ("aluminium", "#C4CCD4")
BRUSHED = ("brushed_steel", "#D2D8DE")
RUBBER = ("rubber", "#1C1E22")

W, D, H = 540, 680, 1780


def build():
    parts = []
    # 4 black rubber caster wheels at z=0 .. 110
    with s3d.facets(8):
        for idx, (cx, cy) in enumerate(((-235, -288), (235, -288), (-235, 288), (235, 288))):
            fork = s3d.at(s3d.material(s3d.box(f"caster_fork_{idx+1}", 42, 42, 46), *ALUM), x=cx, y=cy, z=68)
            wheel = s3d.at(
                s3d.material(s3d.cylinder(f"caster_wheel_{idx+1}", 96, 32), *RUBBER),
                x=cx - 16, y=cy, z=48, ry=90,
            )
            parts.extend([fork, wheel])

    # 4 vertical aluminium corner posts (z=110..1780) + bottom/top perimeter crossbars
    for idx, (px, py) in enumerate(((-252, -322), (252, -322), (-252, 322), (252, 322))):
        post = s3d.at(s3d.material(s3d.box(f"rack_post_{idx+1}", 36, 36, 1670), *ALUM), x=px, y=py, z=110)
        parts.append(post)

    for z_bar, name in ((110, "base"), (1748, "top")):
        bar_f = s3d.at(s3d.material(s3d.box(f"{name}_cross_front", 468, 28, 32), *ALUM), x=0, y=-322, z=z_bar)
        bar_b = s3d.at(s3d.material(s3d.box(f"{name}_cross_back", 468, 28, 32), *ALUM), x=0, y=322, z=z_bar)
        bar_l = s3d.at(s3d.material(s3d.box(f"{name}_cross_left", 28, 608, 32), *ALUM), x=-252, y=0, z=z_bar)
        bar_r = s3d.at(s3d.material(s3d.box(f"{name}_cross_right", 28, 608, 32), *ALUM), x=252, y=0, z=z_bar)
        parts.extend([bar_f, bar_b, bar_l, bar_r])

    # 10 tiers of side pan-slide runners + 7 staggered rimmed brushed_steel baking sheet pans
    pan_tiers = (1, 2, 4, 5, 7, 8, 9)
    for t_i in range(10):
        rz = 230 + t_i * 150
        for side, rx in (("left", -232), ("right", 232)):
            runner = s3d.at(
                s3d.material(s3d.box(f"pan_runner_{side}_{t_i+1}", 22, 608, 16), *ALUM),
                x=rx, y=0, z=rz,
            )
            parts.append(runner)
        if t_i in pan_tiers:
            py_off = -12 if t_i % 2 == 0 else 8
            pan = s3d.at(
                s3d.material(s3d.box(f"sheet_pan_{t_i+1}", 456, 650, 22), *BRUSHED),
                x=0, y=py_off, z=rz + 16,
            )
            parts.append(pan)

    return s3d.assembly("diner_sheet_pan_speed_rack", *parts)
