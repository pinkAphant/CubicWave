"""61-key analog synthesizer seated atop a tubular black steel X-frame floor stand."""
import math
import sand3d as s3d

STEEL = ("steel", "#24272B")
SYNTH_BODY = ("painted_metal", "#2C3038")
WALNUT = ("walnut", "#6B4426")
WHITE_KEY = ("glossy_plastic", "#F3F2EC")
BLACK_KEY = ("plastic", "#1D2024")
GREEN_LED = ("light", "#35E06B")
KNOB_DARK = ("rubber", "#1B1E22")

W, D, H = 1020, 460, 880


def build():
    parts = []
    with s3d.facets(8):
        for side, sx in (("left", -360), ("right", 360)):
            bot_bar = s3d.at(
                s3d.material(s3d.cylinder(f"xstand_foot_bar_{side}", 26, 460), *STEEL),
                x=sx, y=230, z=13, rx=90,
            )
            top_bar = s3d.at(
                s3d.material(s3d.cylinder(f"xstand_top_bar_{side}", 26, 380), *STEEL),
                x=sx, y=190, z=717, rx=90,
            )
            parts.extend([bot_bar, top_bar])

            diag_len = round(math.hypot(360, 700))
            pitch = round(math.degrees(math.atan2(360, 700)), 2)
            leg_a = s3d.at(
                s3d.material(s3d.cylinder(f"xstand_leg_a_{side}", 24, diag_len), *STEEL),
                x=sx, y=-180, z=14, rx=-pitch,
            )
            leg_b = s3d.at(
                s3d.material(s3d.cylinder(f"xstand_leg_b_{side}", 24, diag_len), *STEEL),
                x=sx, y=180, z=14, rx=pitch,
            )
            parts.extend([leg_a, leg_b])

        cross_tie = s3d.at(
            s3d.material(s3d.cylinder("xstand_cross_tie", 24, 720), *STEEL),
            x=-360, y=0, z=365, ry=90,
        )
        parts.append(cross_tie)

    for side, cx in (("left", -492), ("right", 492)):
        cheek = s3d.at(
            s3d.material(s3d.box(f"walnut_cheek_{side}", 36, 400, 130), *WALNUT),
            x=cx, y=0, z=730,
        )
        parts.append(cheek)

    chassis = s3d.at(s3d.material(s3d.box("synth_main_chassis", 948, 388, 92), *SYNTH_BODY), x=0, y=0, z=730)
    parts.append(chassis)

    ctrl_deck = s3d.at(
        s3d.material(s3d.box("control_panel_deck", 940, 176, 42), *SYNTH_BODY),
        x=0, y=96, z=816, rx=14,
    )
    parts.append(ctrl_deck)

    for idx, wx in enumerate((-446, -422)):
        wheel = s3d.at(
            s3d.material(s3d.box(f"pitch_mod_wheel_{idx+1}", 14, 52, 24), *KNOB_DARK),
            x=wx, y=-110, z=816,
        )
        parts.append(wheel)

    white_bed = s3d.at(
        s3d.material(s3d.box("white_keybed_strip", 830, 120, 22), *WHITE_KEY),
        x=38, y=-128, z=806,
    )
    parts.append(white_bed)

    for oct_i in range(5):
        ox = -352 + oct_i * 164
        blk2 = s3d.at(s3d.material(s3d.box(f"black_keys_pair_{oct_i+1}", 42, 72, 16), *BLACK_KEY), x=ox, y=-102, z=826)
        blk3 = s3d.at(s3d.material(s3d.box(f"black_keys_triplet_{oct_i+1}", 66, 72, 16), *BLACK_KEY), x=ox + 78, y=-102, z=826)
        parts.extend([blk2, blk3])

    lcd = s3d.at(s3d.material(s3d.box("green_patch_display", 92, 36, 16), *GREEN_LED), x=-220, y=92, z=850)
    parts.append(lcd)

    with s3d.facets(6):
        for k_i in range(8):
            kx = -80 + k_i * 68
            knob = s3d.at(
                s3d.material(s3d.cylinder(f"panel_knob_{k_i+1}", 18, 22), *KNOB_DARK),
                x=kx, y=104, z=850,
            )
            parts.append(knob)

    for s_i in range(4):
        sx = -390 + s_i * 34
        slider = s3d.at(
            s3d.material(s3d.box(f"panel_slider_{s_i+1}", 14, 34, 20), *KNOB_DARK),
            x=sx, y=94, z=848,
        )
        parts.append(slider)

    return s3d.assembly("inst_synth_61key_xstand", *parts)
