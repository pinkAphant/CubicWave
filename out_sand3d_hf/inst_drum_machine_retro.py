"""1990s hip-hop beat sampler and drum machine."""
import sand3d as s3d

WIDTH = 380
DEPTH = 320
HEIGHT = 96

BEIGE = ("plastic", "#DBD4C3")
GREY_PAD = ("rubber", "#9499A1")
CYAN = ("light", "#4AD0E8")
DARK = ("plastic", "#25282D")
RED = ("plastic", "#C9332B")
SILVER = ("aluminium", "#C6CCD3")


def build():
    s_bot = s3d.at(s3d.rect(WIDTH, DEPTH), z=0)
    s_mid = s3d.at(s3d.rect(WIDTH, DEPTH), z=42)
    s_top = s3d.at(s3d.rect(WIDTH, DEPTH - 20), y=10, z=78)
    chassis = s3d.material(s3d.loft("sampler_chassis", s_bot, s_mid, s_top), *BEIGE)

    parts = [chassis]

    # 4x4 grid of rubber velocity pads on the left
    for row in range(4):
        for col in range(4):
            px = -148 + col * 42
            py = -104 + row * 42
            pad = s3d.at(
                s3d.material(s3d.box(f"drum_pad_{row}_{col}", 34, 34, 12), *GREY_PAD),
                x=px,
                y=py,
                z=74,
            )
            parts.append(pad)

    # Tilted backlit cyan LCD screen at top center (stays <= 96 mm)
    lcd_bezel = s3d.at(
        s3d.material(s3d.box("lcd_bezel", 150, 70, 14), *DARK),
        x=0,
        y=96,
        z=72,
        rx=8,
    )
    lcd_screen = s3d.at(
        s3d.material(s3d.box("lcd_cyan_screen", 130, 52, 12), *CYAN),
        x=0,
        y=96,
        z=78,
        rx=8,
    )
    parts.extend([lcd_bezel, lcd_screen])

    # Big data-wheel dial on the right (78 + 18 = 96 mm exact)
    with s3d.facets(12):
        dial = s3d.at(
            s3d.material(s3d.cylinder("data_wheel_dial", 54, 18), *SILVER),
            x=110,
            y=18,
            z=78,
        )
        gain_knob = s3d.at(
            s3d.material(s3d.cylinder("volume_knob", 22, 18), *DARK),
            x=136,
            y=96,
            z=78,
        )
    parts.extend([dial, gain_knob])

    # Red and black transport buttons
    for idx, (bx, mat) in enumerate(
        [(58, RED), (88, RED), (118, DARK), (148, DARK)]
    ):
        btn = s3d.at(
            s3d.material(s3d.box(f"transport_btn_{idx}", 22, 18, 12), *mat),
            x=bx,
            y=-104,
            z=74,
        )
        parts.append(btn)

    for idx in range(3):
        fbtn = s3d.at(
            s3d.material(s3d.box(f"function_btn_{idx}", 24, 14, 10), *DARK),
            x=58 + idx * 32,
            y=-54,
            z=74,
        )
        parts.append(fbtn)

    return s3d.assembly("inst_drum_machine_retro", *parts)
