"""Analog tabletop eigenfruit synthesizer console with walnut cheeks, crimson deck, keyboard, and brass knobs."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3620")
CRIMSON = ("painted_metal", "#B61E3A")
IVORY = ("ceramic", "#F4EFE4")
EBONY = ("rubber", "#1E1F22")
BRASS = ("brass", "#D6AA44")
LIME = ("light", "#75F062")


def build():
    parts = []
    # Main chassis seated at z=0
    chassis = s3d.at(s3d.material(s3d.box("synth_chassis", 640, 340, 76), *CRIMSON), z=0)
    parts.append(chassis)

    # Left & right walnut side cheeks
    for side, sx in [("left", -338), ("right", 338)]:
        cheek = s3d.at(
            s3d.material(s3d.box(f"walnut_cheek_{side}", 36, 360, 108), *WALNUT),
            x=sx,
            y=0,
            z=0,
        )
        parts.append(cheek)

    # Upper angled control deck
    deck = s3d.at(
        s3d.material(s3d.box("control_deck", 640, 180, 48), *CRIMSON),
        x=0,
        y=80,
        z=76,
    )
    parts.append(deck)

    # Glowing lime LED status strip
    led_bar = s3d.at(
        s3d.material(s3d.box("led_status_bar", 260, 20, 18), *LIME),
        x=-140,
        y=120,
        z=124,
    )
    parts.append(led_bar)

    # 6 brass rotary control knobs on control deck
    with s3d.facets(12):
        for i in range(6):
            kx = -220 + i * 88
            knob = s3d.at(
                s3d.material(s3d.cylinder(f"rotary_knob_{i}", 34, 28), *BRASS),
                x=kx,
                y=40,
                z=124,
            )
            parts.append(knob)

    # 12 white ivory keys along front (-Y)
    for k in range(12):
        kx = -275 + k * 50
        key = s3d.at(
            s3d.material(s3d.box(f"white_key_{k}", 42, 130, 26), *IVORY),
            x=kx,
            y=-90,
            z=76,
        )
        parts.append(key)

    # 8 black sharps/flats on top of white keys
    for idx, kx in enumerate([-250, -200, -100, -50, 0, 100, 150, 200]):
        bkey = s3d.at(
            s3d.material(s3d.box(f"black_key_{idx}", 24, 76, 20), *EBONY),
            x=kx,
            y=-62,
            z=102,
        )
        parts.append(bkey)

    return s3d.assembly("rmb_eigenfruit_synth_console", *parts)
