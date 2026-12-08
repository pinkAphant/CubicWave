"""Stylized low-poly tennis umpire high chair with A-frame legs, ladder rungs, writing arm, and green sunshade canopy."""
import sand3d as s3d

ALU = ("aluminium", "#C4CCD4")
FABRIC = ("fabric", "#1E5838")
DARK = ("painted_metal", "#23282D")

W, D, H = 950, 1350, 2150


def build():
    parts = []
    # 4 A-frame aluminium legs (z=0..1480)
    for sx in (-1, 1):
        for sy in (-1, 1):
            leg = s3d.at(
                s3d.material(s3d.box(f"umpire_leg_{sx}_{sy}", 48, 48, 1480), *ALU),
                x=sx * 380,
                y=sy * 520,
                z=0,
            )
            parts.append(leg)

    # Cross braces & ladder rungs on -Y side
    for rz in (320, 640, 960, 1280):
        rung = s3d.at(
            s3d.material(s3d.box(f"ladder_rung_{rz}", 760, 36, 36), *ALU),
            x=0,
            y=-520,
            z=rz,
        )
        parts.append(rung)

    # Umpire seat box (z=1480..1560) + backrest (z=1560..1920)
    seat = s3d.at(
        s3d.material(s3d.box("umpire_seat", 820, 820, 80), *ALU),
        x=0,
        y=0,
        z=1480,
    )
    backrest = s3d.at(
        s3d.material(s3d.box("umpire_backrest", 820, 60, 360), *ALU),
        x=0,
        y=380,
        z=1560,
    )
    parts.extend([seat, backrest])

    # Writing arm shelf on +X side (z=1560..1600)
    arm_shelf = s3d.at(
        s3d.material(s3d.box("writing_arm_shelf", 260, 420, 40), *DARK),
        x=460,
        y=-120,
        z=1560,
    )
    parts.append(arm_shelf)

    # Fabric sunshade canopy (z=1920..2150)
    canopy_post_l = s3d.at(
        s3d.material(s3d.box("canopy_post_l", 36, 36, 440), *ALU),
        x=-380,
        y=-380,
        z=1560,
    )
    canopy_post_r = s3d.at(
        s3d.material(s3d.box("canopy_post_r", 36, 36, 440), *ALU),
        x=380,
        y=-380,
        z=1560,
    )
    canopy_roof = s3d.at(
        s3d.material(s3d.box("sunshade_canopy", 950, 1350, 40), *FABRIC),
        x=0,
        y=0,
        z=2000,
    )
    parts.extend([canopy_post_l, canopy_post_r, canopy_roof])

    return s3d.assembly("ev_scoreboard_tennis_umpire_chair", *parts)
