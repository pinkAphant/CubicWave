"""Two-channel battle scratch DJ mixer with chrome crossfader and VU meters."""
import sand3d as s3d

MIXER_DARK = ("painted_metal", "#24282E")
CHROME = ("chrome", "#C0C8D0")
VU_GREEN = ("light", "#44E892")
KNOB_DARK = ("painted_metal", "#14161A")

WIDTH = 240
DEPTH = 320
HEIGHT = 108


def build():
    parts = []
    # Main mixer chassis (240 x 320 x 48 at z=0)
    chassis = s3d.at(
        s3d.material(s3d.box("mixer_chassis", WIDTH, DEPTH, 48), *MIXER_DARK),
        z=0,
    )
    parts.append(chassis)

    # Chrome crossfader track & cap seated on top (z=48..64)
    xf_track = s3d.at(
        s3d.material(s3d.box("crossfader_track", 140, 14, 10), *KNOB_DARK),
        y=-90,
        z=48,
    )
    xf_cap = s3d.at(
        s3d.material(s3d.box("crossfader_cap", 24, 32, 16), *CHROME),
        x=-18,
        y=-90,
        z=58,
    )
    parts.extend([xf_track, xf_cap])

    # 4 EQ rotary knobs (2 per channel) seated on top (z=48..76)
    with s3d.facets(8):
        for k_idx, (kx, ky) in enumerate([
            (-64, 10),
            (-64, 64),
            (64, 10),
            (64, 64),
        ]):
            knob = s3d.at(
                s3d.material(s3d.cylinder(f"eq_knob_{k_idx}", 26, 28), *KNOB_DARK),
                x=kx,
                y=ky,
                z=48,
            )
            parts.append(knob)

    # Twin glowing green VU meter strips on rear deck (z=48..60)
    for side, mx in [("left", -64), ("right", 64)]:
        vu = s3d.at(
            s3d.material(s3d.box(f"vu_meter_{side}", 28, 72, 12), *VU_GREEN),
            x=mx,
            y=110,
            z=48,
        )
        parts.append(vu)

    return s3d.assembly("dj_mixer_2ch_scratch", *parts)
