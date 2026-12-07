"""Pro 2-channel club DJ battle mixer with EQ knobs, LED meters, and sliding crossfader."""
import sand3d as s3d

MIXER_W = 260
MIXER_D = 356

DARK_METAL = ("painted_metal", "#262A30")
RUBBER = ("rubber", "#1B1E22")
STEEL = ("brushed_steel", "#CBD0D6")
LED_GREEN = ("light", "#3BE06A")
LED_AMBER = ("light", "#FFB840")
LED_RED = ("light", "#FF3B30")


def build():
    base_chassis = s3d.at(
        s3d.material(s3d.box("mixer_base_chassis", MIXER_W, MIXER_D, 80), *DARK_METAL),
        z=0,
    )
    rear_riser = s3d.at(
        s3d.material(s3d.box("mixer_rear_riser", MIXER_W, 178, 14), *DARK_METAL),
        y=89, z=80,
    )
    parts = [base_chassis, rear_riser]

    with s3d.facets(8):
        for ch_name, kx in [("ch1", -76), ("ch2", 76)]:
            for band, ky in [("hi", 136), ("mid", 86), ("low", 36)]:
                parts.append(
                    s3d.at(
                        s3d.material(s3d.cylinder(f"{ch_name}_eq_{band}", 24, 18), *RUBBER),
                        x=kx, y=ky, z=94,
                    )
                )

    for ch_name, fx in [("ch1", -76), ("ch2", 76)]:
        parts.append(
            s3d.at(s3d.material(s3d.box(f"{ch_name}_fader_track", 10, 88, 10), *RUBBER), x=fx, y=-62, z=80)
        )
        parts.append(
            s3d.at(s3d.material(s3d.box(f"{ch_name}_fader_cap", 26, 18, 14), *STEEL), x=fx, y=-52, z=90)
        )

    for side, lx in [("l", -14), ("r", 14)]:
        parts.append(
            s3d.at(s3d.material(s3d.box(f"led_green_{side}", 12, 46, 10), *LED_GREEN), x=lx, y=44, z=94)
        )
        parts.append(
            s3d.at(s3d.material(s3d.box(f"led_amber_{side}", 12, 22, 10), *LED_AMBER), x=lx, y=82, z=94)
        )
        parts.append(
            s3d.at(s3d.material(s3d.box(f"led_red_{side}", 12, 14, 10), *LED_RED), x=lx, y=104, z=94)
        )

    xf_track = s3d.at(
        s3d.material(s3d.box("crossfader_track", 104, 10, 10), *RUBBER),
        y=-136, z=80,
    )
    xf_knob = s3d.at(
        s3d.material(s3d.box("crossfader_knob", 18, 26, 14), *STEEL),
        y=-136, z=90,
    )
    parts.extend([xf_track, xf_knob])

    s3d.joint(
        "crossfader_slide",
        xf_knob,
        on=s3d.bbox(base_chassis, "-Y+Z"),
        kind="prismatic",
        axis="X",
        range=(-38, 38),
    )
    return s3d.assembly("inst_dj_mixer_2ch", *parts)
