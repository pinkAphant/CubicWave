"""Complete twin-turntable DJ battle console on Z-frame table at z=0."""
import sand3d as s3d

TABLE = ("steel", "#2B2F36")
COFFIN = ("plastic", "#22252A")
ALU = ("aluminium", "#C4CCD2")
VINYL = ("glossy_plastic", "#181A1E")
METER = ("light", "#38D9F5")
FADER = ("chrome", "#D8DFE4")


def build():
    parts = []
    # Folding Z-frame performance table (z=0..740)
    for sx in (-1, 1):
        foot = s3d.at(s3d.material(s3d.box(f"table_foot_{sx}", 60, 520, 36), *TABLE), x=sx * 540, z=0)
        strut = s3d.at(s3d.material(s3d.box(f"table_strut_{sx}", 50, 50, 710), *TABLE), x=sx * 540, z=36)
        parts.extend([foot, strut])
    crossbar = s3d.at(s3d.material(s3d.box("table_crossbar", 1140, 50, 50), *TABLE), z=690)
    parts.append(crossbar)

    # Aluminium-trimmed black plastic flight coffin (1360 x 500 x 140 at z=740..880)
    coffin = s3d.at(s3d.material(s3d.box("flight_coffin", 1360, 500, 140), *COFFIN), z=740)
    trim_f = s3d.at(s3d.material(s3d.box("coffin_trim_f", 1352, 14, 24), *ALU), y=-245, z=852)
    trim_b = s3d.at(s3d.material(s3d.box("coffin_trim_b", 1352, 14, 24), *ALU), y=245, z=852)
    parts.extend([coffin, trim_f, trim_b])

    # Two flanking direct-drive turntables with vinyl discs and tonearms
    with s3d.facets(16):
        for sx in (-1, 1):
            disc = s3d.at(s3d.material(s3d.cylinder(f"vinyl_disc_{sx}", 300, 12), *VINYL), x=sx * 430, z=880)
            parts.append(disc)
            tonearm = s3d.at(s3d.material(s3d.box(f"tonearm_{sx}", 14, 180, 14), *ALU), x=sx * 590, y=40, z=880)
            parts.append(tonearm)

    # Central 2-channel mixer with lit EQ meters
    mixer = s3d.at(s3d.material(s3d.box("dj_mixer_deck", 320, 420, 26), *TABLE), z=880)
    meter_l = s3d.at(s3d.material(s3d.box("eq_meter_l", 24, 140, 12), *METER), x=-40, y=40, z=904)
    meter_r = s3d.at(s3d.material(s3d.box("eq_meter_r", 24, 140, 12), *METER), x=40, y=40, z=904)
    parts.extend([mixer, meter_l, meter_r])

    # Sliding horizontal crossfader on prismatic joint
    crossfader = s3d.at(s3d.material(s3d.box("crossfader_knob", 20, 44, 24), *FADER), y=-140, z=904)
    slide = s3d.joint(
        "crossfader_slide",
        crossfader,
        on=s3d.bbox(coffin, "+Z"),
        kind="prismatic",
        axis="X",
        range=(-38, 38),
    )

    # Raised side laptop tray (top at z=940)
    tray_post = s3d.at(s3d.material(s3d.box("laptop_tray_post", 30, 30, 50), *TABLE), x=480, y=140, z=876)
    tray = s3d.at(s3d.material(s3d.box("laptop_tray", 320, 240, 16), *TABLE), x=480, y=140, z=924)
    parts.extend([tray_post, tray])

    return s3d.assembly("inst_dj_rig_dual_console", *parts, slide)
