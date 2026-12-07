"""C12 3000x6000x1920 mm 10-step skatepark double-set with twin hubbas."""
import sand3d as s3d

CONCRETE = ("concrete", "#D4D0C5")
HUBBA_CONC = ("concrete", "#C4C0B5")
STEEL = ("brushed_steel", "#B5BCC4")


def build():
    parts = []

    base_slab = s3d.at(
        s3d.material(s3d.box("doubleset_base_slab", 3000, 6000, 200), *CONCRETE),
        x=0,
        y=0,
        z=0,
    )
    parts.append(base_slab)

    # Lower 5-step run (y=-1600..-100, 300 mm tread, 130 mm rise per step -> z=850)
    for i in range(5):
        step_z = 200 + (i + 1) * 130
        step = s3d.at(
            s3d.material(s3d.box(f"lower_step_{i}", 2000, 300, step_z - 200), *CONCRETE),
            x=0,
            y=-1450 + i * 300,
            z=200,
        )
        parts.append(step)

    # 1400 mm mid-landing (y=-100..+1300, z=850)
    mid_landing = s3d.at(
        s3d.material(s3d.box("mid_landing_deck", 2000, 1400, 650), *CONCRETE),
        x=0,
        y=600,
        z=200,
    )
    parts.append(mid_landing)

    # Upper 5-step run (y=+1300..+2800 -> z=1500)
    for i in range(5):
        step_z = 850 + (i + 1) * 130
        step = s3d.at(
            s3d.material(s3d.box(f"upper_step_{i}", 2000, 300, step_z - 200), *CONCRETE),
            x=0,
            y=1450 + i * 300,
            z=200,
        )
        parts.append(step)

    # Twin 492 mm wide concrete hubba ledges on ±X rising 420 mm above steps (top z=1920)
    # For ry=90, poly points are (-Z_local, Y)
    hubba_pts = [
        (-420, -1600),
        (-1070, -100),
        (-1070, 1300),
        (-1720, 2800),
        (-1720, 2996),
        (0, 2996),
        (0, -1600),
    ]
    for side, sx in (("left", -1496), ("right", 1004)):
        hubba = s3d.at(
            s3d.material(s3d.extrude(f"hubba_ledge_{side}", s3d.poly(hubba_pts), 492), *HUBBA_CONC),
            x=sx,
            y=0,
            z=200,
            ry=90,
        )
        coping_mid = s3d.at(
            s3d.material(s3d.box(f"hubba_coping_mid_{side}", 484, 1400, 24), *STEEL),
            x=sx + 246,
            y=600,
            z=1270,
        )
        parts.extend([hubba, coping_mid])

    return s3d.assembly("c12_skate_hubba_double_set_3x6", *parts)
