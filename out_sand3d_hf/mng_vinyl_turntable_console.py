"""Mid-century modern mango-teak vinyl turntable console with tapered brass-tipped legs, record cubby, platter, and tonearm."""
import sand3d as s3d

W, D, H = 960, 460, 740
LEG_H = 340
CAB_H = 360

TEAK = ("walnut", "#6E4222")
MANGO = ("painted_metal", "#F5A623")
BRASS = ("brass", "#D8A84E")
STEEL = ("brushed_steel", "#C4CCD2")
DARK = ("plastic", "#1E2024")
CORAL = ("painted_metal", "#E5593F")
LEAF = ("leaf", "#2E7D4F")


def build():
    parts = []
    # Four tapered brass-tipped legs seated at z = 0
    with s3d.facets(10):
        for i, (lx, ly) in enumerate(((-410, -170), (410, -170), (-410, 170), (410, 170))):
            tip = s3d.at(
                s3d.material(s3d.cylinder(f"leg_brass_tip_{i}", 34, 70), *BRASS),
                x=lx, y=ly, z=0,
            )
            leg = s3d.at(
                s3d.material(s3d.cone(f"tapered_leg_{i}", 36, LEG_H - 70, d2=58), *TEAK),
                x=lx, y=ly, z=70,
            )
            parts.extend([tip, leg])

    # Main console cabinet with carved record-storage cubby on left & amp face on right
    cabinet = s3d.box("turntable_console_cabinet", W, D, CAB_H)
    cubby = s3d.at(s3d.box("vinyl_record_cubby", 440, D - 40, CAB_H - 60), x=-220, y=-20, z=30)
    cabinet = s3d.cut(cabinet, cubby)
    s3d.material(cabinet, *TEAK)
    s3d.at(cabinet, z=LEG_H)
    parts.append(cabinet)

    # Stacked colorful vinyl record sleeves inside cubby
    sleeve_mats = (MANGO, CORAL, LEAF, MANGO, CORAL)
    for i, smat in enumerate(sleeve_mats):
        sleeve = s3d.at(
            s3d.material(s3d.box(f"vinyl_sleeve_{i}", 24, 310, 290), *smat),
            x=-380 + i * 44, y=10, z=LEG_H + 30,
        )
        parts.append(sleeve)

    # Brushed steel amp faceplate + rotary brass knobs on right front
    amp_plate = s3d.at(
        s3d.material(s3d.box("amp_faceplate", 380, 14, 140), *STEEL),
        x=230, y=-D // 2 - 7, z=LEG_H + 160,
    )
    parts.append(amp_plate)
    with s3d.facets(10):
        for i, kx in enumerate((120, 230, 340)):
            knob = s3d.at(
                s3d.material(s3d.cylinder(f"amp_knob_{i}", 42, 24), *BRASS),
                x=kx, y=-D // 2 - 14, z=LEG_H + 210, rx=90,
            )
            parts.append(knob)

    # Top turntable plinth, steel platter, vinyl LP, and tonearm
    tt_plinth = s3d.at(
        s3d.material(s3d.box("turntable_top_plinth", 480, 380, 36), *MANGO),
        x=-140, z=LEG_H + CAB_H,
    )
    parts.append(tt_plinth)
    with s3d.facets(12):
        platter = s3d.at(
            s3d.material(s3d.cylinder("turntable_platter", 310, 22), *STEEL),
            x=-180, z=LEG_H + CAB_H + 36,
        )
        vinyl_lp = s3d.at(
            s3d.material(s3d.cylinder("vinyl_lp_disc", 296, 10), *DARK),
            x=-180, z=LEG_H + CAB_H + 58,
        )
        spindle = s3d.at(
            s3d.material(s3d.cylinder("turntable_spindle", 14, 24), *BRASS),
            x=-180, z=LEG_H + CAB_H + 68,
        )
        arm_base = s3d.at(
            s3d.material(s3d.cylinder("tonearm_gimbal_base", 54, 44), *BRASS),
            x=40, y=110, z=LEG_H + CAB_H + 36,
        )
        parts.extend([platter, vinyl_lp, spindle, arm_base])

    tonearm = s3d.at(
        s3d.material(s3d.box("tonearm_tube", 14, 210, 14), *STEEL),
        x=40, y=15, z=LEG_H + CAB_H + 70, rz=-12,
    )
    parts.append(tonearm)

    return s3d.assembly("mng_vinyl_turntable_console", *parts)
