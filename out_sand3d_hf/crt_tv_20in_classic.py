"""crt_tv_20in_classic — 540x480x470 mm classic 20-inch black-bezel CRT,
curved glass screen at -Y, rear electron-gun shroud with vents, rubber feet."""
import sand3d as s3d

PLASTIC = ("plastic", "#292C31")
GLASS = ("glass", "#1C232A")
RUBBER = ("rubber", "#181A1C")


def build():
    parts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            foot = s3d.at(s3d.box(f"rubber_foot_{sx}_{sy}", 70, 70, 28),
                          x=sx * 200, y=-80 if sy > 0 else -160, z=0)
            parts.append(s3d.material(foot, *RUBBER))

    front = s3d.at(s3d.box("front_housing", 540, 240, 446), y=-120, z=24)
    parts.append(s3d.material(front, *PLASTIC))

    shroud = s3d.at(s3d.box("rear_gun_shroud", 340, 240, 320), y=100, z=75)
    for i in range(4):
        shroud = s3d.cut(shroud, s3d.at(
            s3d.box(f"vent_slot_{i}", 180, 120, 12), y=100, z=389))
    parts.append(s3d.material(shroud, *PLASTIC))

    screen = s3d.at(s3d.chamfer(s3d.box("crt_glass_tube", 430, 20, 320), 18),
                    y=-250, z=90)
    parts.append(s3d.material(screen, *GLASS))

    bar = s3d.at(s3d.box("control_bar", 320, 12, 40), y=-245, z=40)
    parts.append(s3d.material(bar, *PLASTIC))
    with s3d.facets(8):
        for i in range(3):
            btn = s3d.at(s3d.sphere(f"control_button_{i}", 22),
                         x=-80 + i * 80, y=-248, z=60)
            parts.append(s3d.material(btn, *PLASTIC))
    return s3d.assembly("crt_tv_20in_classic", *parts)
