"""Floor-standing enterprise multifunction office photocopier with ADF lid and paper trays."""
import sand3d as s3d

COOL_GREY = ("plastic", "#DCE0E2")
CHARCOAL = ("plastic", "#32363C")
RUBBER = ("rubber", "#1E2024")
CYAN = ("light", "#48C6F0")
GREEN = ("light", "#3EE876")
PAPER = ("plastic", "#F5F5F0")
GLASS = ("glass", "#D6E8F0")

WIDTH = 880
DEPTH = 680
HEIGHT = 1140


def build():
    parts = []
    # 4 caster wheels at z=0..60 (ry=90 centers Z at z=30)
    with s3d.facets(8):
        for wx in (-240, 300):
            for wy in (-260, 260):
                caster = s3d.at(
                    s3d.material(s3d.cylinder(f"copier_caster_{wx}_{wy}", 60, 30), *RUBBER),
                    x=wx,
                    y=wy,
                    z=30,
                    ry=90,
                )
                parts.append(caster)

    # Main copier body (680 x 670 x 900 at z=60..960, shifted +X so finisher tray reaches -440..+440)
    body_outer = s3d.at(s3d.material(s3d.box("copier_main_body", 680, DEPTH - 10, 900), *COOL_GREY), x=100, y=5, z=60)
    cav_1 = s3d.at(s3d.box("copier_tray_cav_1", 536, 580, 160), x=100, y=-70, z=140)
    cav_2 = s3d.at(s3d.box("copier_tray_cav_2", 536, 580, 160), x=100, y=-70, z=340)
    body = s3d.cut(body_outer, cav_1, cav_2)
    parts.append(body)

    # Projecting left-side collator finisher tray (-X)
    finisher = s3d.at(s3d.material(s3d.box("copier_finisher_tray", 200, 440, 180), *CHARCOAL), x=-340, z=680)
    # Angled touch-screen control bezel with glowing cyan screen & green start button
    panel = s3d.at(s3d.material(s3d.box("copier_control_panel", 280, 140, 40), *CHARCOAL), x=280, y=-270, z=960)
    lcd = s3d.at(s3d.material(s3d.box("copier_touch_screen", 180, 90, 14), *CYAN), x=250, y=-270, z=992)
    start_btn = s3d.at(s3d.material(s3d.box("copier_start_btn", 32, 32, 14), *GREEN), x=370, y=-270, z=992)
    # Glass scanner platen at z=956
    platen = s3d.at(s3d.material(s3d.box("copier_scanner_platen", 540, 480, 12), *GLASS), x=60, y=40, z=954)
    parts.extend([finisher, panel, lcd, start_btn, platen])

    # TWO sliding paper trays holding white paper reams via paper_tray_1 & paper_tray_2
    for tname, tz in [("paper_tray_1", 145), ("paper_tray_2", 345)]:
        tr_box = s3d.at(s3d.material(s3d.box(f"{tname}_box", 500, 520, 40), *CHARCOAL), x=100, y=-60, z=tz)
        ream = s3d.at(s3d.material(s3d.box(f"{tname}_ream", 460, 460, 76), *PAPER), x=100, y=-60, z=tz + 36)
        tr_face = s3d.at(s3d.material(s3d.box(f"{tname}_face", 524, 20, 150), *COOL_GREY), x=100, y=-330, z=tz - 4)
        grp = s3d.group(f"{tname}_grp", tr_box, ream, tr_face)
        parts.append(s3d.joint(tname, grp, on=s3d.bbox(body, "-Y"), kind="prismatic", axis="-Y", range=(0, 340)))

    # Heavy hinged automatic document-feeder lid via scanner_lid_hinge (reaching z=1140)
    adf_base = s3d.at(s3d.material(s3d.box("copier_adf_lid", 620, 540, 100), *COOL_GREY), x=70, y=50, z=966)
    adf_top = s3d.at(s3d.material(s3d.box("copier_adf_feeder", 380, 420, 74), *CHARCOAL), x=-10, y=50, z=1066)
    lid_grp = s3d.group("copier_adf_group", adf_base, adf_top)
    parts.append(s3d.joint("scanner_lid_hinge", lid_grp, on=s3d.bbox(body, "+Y+Z"), kind="revolute", axis="X", range=(0, 75)))

    return s3d.assembly("office_photocopier_mfp", *parts)
