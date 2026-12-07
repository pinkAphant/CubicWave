"""Club-standard direct-drive DJ turntable deck with platter, vinyl, tonearm, and pitch fader."""
import sand3d as s3d

DECK_W = 450
DECK_D = 356

RUBBER = ("rubber", "#22252A")
BRUSHED = ("brushed_steel", "#A9B0B8")
ALU = ("aluminium", "#CDD2D8")
VINYL = ("glossy_plastic", "#181A1E")
ORANGE = ("plastic", "#E86A28")
CHROME = ("chrome", "#D6DBE1")
RED_LED = ("light", "#FF3B30")


def build():
    parts = []
    with s3d.facets(8):
        for name, fx, fy in [
            ("foot_fl", -180, -134),
            ("foot_fr", 180, -134),
            ("foot_bl", -180, 134),
            ("foot_br", 180, 134),
        ]:
            parts.append(
                s3d.at(s3d.material(s3d.cylinder(name, 52, 16), *RUBBER), x=fx, y=fy, z=0)
            )

    plinth = s3d.at(
        s3d.material(s3d.box("rubber_isolation_plinth", DECK_W - 14, DECK_D - 14, 24), *RUBBER),
        z=16,
    )
    top_deck = s3d.at(
        s3d.material(s3d.box("brushed_steel_deck", DECK_W, DECK_D, 32), *BRUSHED),
        z=40,
    )
    parts.extend([plinth, top_deck])

    with s3d.facets(16):
        platter = s3d.at(
            s3d.material(s3d.cylinder("strobed_platter", 316, 22), *ALU),
            x=-46, z=72,
        )
        vinyl_record = s3d.at(
            s3d.material(s3d.cylinder("vinyl_record_12in", 296, 12), *VINYL),
            x=-46, z=94,
        )
        center_label = s3d.at(
            s3d.material(s3d.cylinder("record_orange_label", 96, 10), *ORANGE),
            x=-46, z=106,
        )
        parts.extend([platter, vinyl_record, center_label])

    with s3d.facets(8):
        spindle = s3d.at(
            s3d.material(s3d.cylinder("center_spindle", 12, 30), *CHROME),
            x=-46, z=116,
        )
        strobe_tower = s3d.at(
            s3d.material(s3d.cylinder("strobe_tower", 22, 28), *RUBBER),
            x=-202, y=-150, z=68,
        )
        strobe_light = s3d.at(
            s3d.material(s3d.box("strobe_red_led", 12, 12, 14), *RED_LED),
            x=-198, y=-142, z=96,
        )
        tonearm_base = s3d.at(
            s3d.material(s3d.cylinder("tonearm_gimbal_base", 68, 28), *RUBBER),
            x=152, y=82, z=72,
        )
        tonearm_pivot = s3d.at(
            s3d.material(s3d.cylinder("tonearm_pivot_post", 26, 20), *CHROME),
            x=152, y=82, z=100,
        )
        parts.extend([spindle, strobe_tower, strobe_light, tonearm_base, tonearm_pivot])

    tonearm_tube = s3d.at(
        s3d.material(s3d.box("chrome_s_tonearm", 12, 184, 12), *CHROME),
        x=140, y=-4, z=112, rz=-12,
    )
    headshell = s3d.at(
        s3d.material(s3d.box("cartridge_headshell", 22, 40, 14), *RUBBER),
        x=118, y=-96, z=108, rz=-12,
    )
    start_stop_pad = s3d.at(
        s3d.material(s3d.box("start_stop_pad", 52, 38, 16), *ALU),
        x=-184, y=-96, z=68,
    )
    pitch_track = s3d.at(
        s3d.material(s3d.box("pitch_fader_track", 14, 120, 14), *RUBBER),
        x=188, y=-54, z=68,
    )
    pitch_knob = s3d.at(
        s3d.material(s3d.box("pitch_fader_knob", 26, 20, 14), *ALU),
        x=188, y=-54, z=82,
    )
    parts.extend([tonearm_tube, headshell, start_stop_pad, pitch_track, pitch_knob])

    s3d.joint(
        "pitch_fader_slide",
        pitch_knob,
        on=s3d.bbox(top_deck, "+X+Z"),
        kind="prismatic",
        axis="Y",
        range=(-50, 50),
    )
    return s3d.assembly("inst_dj_turntable_deck", *parts)
